"""Check the camera assembly handoff without loading KiCad or FreeCAD."""
from hashlib import sha256
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree
from zipfile import ZipFile


CAD = Path(__file__).resolve().parents[1] / "cad"
KICAD = CAD / "kicad"
FREECAD = CAD / "freecad"
STEP = CAD / "step"


class CameraAssemblyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with ZipFile(FREECAD / "DECXIN-3478V1_assembly.FCStd") as archive:
            cls.document = ElementTree.fromstring(archive.read("Document.xml"))

    def test_solder_mask_openings_survive_assembly_export(self):
        def opening_counts(step):
            # Each KiCad mask is a single open shell. Its face has one
            # outer boundary and one inner boundary per opening.
            faces = re.findall(rb"OPEN_SHELL\s*\('[^']*',\s*\((#\d+)\)\)", step)
            self.assertEqual(len(faces), 2, "Expected front and back solder masks")
            counts = []
            for face in faces:
                match = re.search(face + rb"\s*=\s*ADVANCED_FACE\s*\('[^']*',\s*\(([^)]+)\)", step)
                self.assertIsNotNone(match)
                counts.append(match[1].count(b"#") - 1)
            self.assertGreater(min(counts), 0)
            return sorted(counts)

        board = (STEP / "pcb.step").read_bytes()
        self.assertEqual(board.count(b"PRODUCT('DECXIN-3478V1_soldermask'"), 2)
        assembly = (STEP / "DECXIN-3478V1_assembly.step").read_bytes()
        self.assertEqual(opening_counts(assembly), opening_counts(board))

    def test_pcb_snapshot_matches_kicad_export(self):
        digest = self.document.find(
            "./ObjectData/Object[@name='PCB']/Properties/Property[@name='SourceSHA256']/String"
        )
        self.assertIsNotNone(digest)
        self.assertEqual(
            digest.get("value"),
            sha256((STEP / "pcb.step").read_bytes()).hexdigest(),
            "Run cad/freecad/RefreshPCB.FCMacro and save the assembly after re-exporting pcb.step",
        )

    def test_mechanical_links_are_relative_and_share_the_fastener(self):
        links = self.document.findall(".//Property[@name='LinkedObject']/XLink")
        self.assertCountEqual(
            [link.get("file") for link in links],
            ["M12_holder.FCStd", "Fisheye_200deg.FCStd",
             "Holder_screw.FCStd", "Holder_screw.FCStd"],
        )
        for link in links:
            source = FREECAD / link.get("file")
            with self.subTest(source=source.name), ZipFile(source) as archive:
                part = ElementTree.fromstring(archive.read("Document.xml"))
                objects = part.findall("./Objects/Object")
                self.assertIn(link.get("name"), {obj.get("name") for obj in objects})
                self.assertTrue((STEP / (source.stem + ".step")).is_file())

    def test_camera_board_excludes_freecad_assembly_and_mechanics(self):
        board = (KICAD / "DECXIN-3478V1.kicad_pcb").read_text(encoding="utf-8")
        models = {Path(path).stem for path in re.findall(r'\(model\s+"([^"]+)"', board)}
        self.assertIn("AR0234_envelope", models)
        self.assertIn("FPC_22P_P0.5", models)
        mechanical = {path.stem for path in FREECAD.glob("*.FCStd")}
        self.assertFalse(models & mechanical, "Mechanical parts belong in the FreeCAD assembly")

    def test_project_models_resolve_from_the_kicad_directory(self):
        files = [KICAD / "DECXIN-3478V1.kicad_pcb", *KICAD.glob("DECXIN.pretty/*.kicad_mod")]
        for source in files:
            text = source.read_text(encoding="utf-8")
            for path in re.findall(r'\(model\s+"\$\{KIPRJMOD\}/([^"]+)"', text):
                with self.subTest(source=source.name, model=path):
                    self.assertTrue((KICAD / path).is_file())
        carrier = KICAD / "DECXIN.pretty" / "DECXIN-3478V1_Mount_4mm.kicad_mod"
        self.assertIn("${KIPRJMOD}/../step/DECXIN-3478V1_assembly.step",
                      carrier.read_text(encoding="utf-8"))
