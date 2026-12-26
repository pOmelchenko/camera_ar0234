"""Check the camera assembly handoff without loading KiCad or FreeCAD."""
from hashlib import sha256
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree
from zipfile import ZipFile


MODELS = Path(__file__).resolve().parents[1] / "cad" / "models"


class CameraAssemblyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with ZipFile(MODELS / "DECXIN-3478V1_assembly.FCStd") as archive:
            cls.document = ElementTree.fromstring(archive.read("Document.xml"))

    def test_pcb_snapshot_matches_kicad_export(self):
        digest = self.document.find(
            "./ObjectData/Object[@name='PCB']/Properties/Property[@name='SourceSHA256']/String"
        )
        self.assertIsNotNone(digest)
        self.assertEqual(
            digest.get("value"),
            sha256((MODELS / "pcb.step").read_bytes()).hexdigest(),
            "Run cad/RefreshPCB.FCMacro and save the assembly after re-exporting pcb.step",
        )

    def test_mechanical_links_are_relative_and_share_the_fastener(self):
        links = self.document.findall(".//Property[@name='LinkedObject']/XLink")
        self.assertCountEqual(
            [link.get("file") for link in links],
            ["M12_holder.FCStd", "Fisheye_200deg.FCStd",
             "Holder_screw.FCStd", "Holder_screw.FCStd"],
        )
        for link in links:
            source = MODELS / link.get("file")
            with self.subTest(source=source.name), ZipFile(source) as archive:
                part = ElementTree.fromstring(archive.read("Document.xml"))
                objects = part.findall("./Objects/Object")
                self.assertIn(link.get("name"), {obj.get("name") for obj in objects})
                self.assertTrue(source.with_suffix(".step").is_file())

    def test_camera_board_excludes_freecad_assembly_and_mechanics(self):
        board = (MODELS.parent / "DECXIN-3478V1.kicad_pcb").read_text(encoding="utf-8")
        models = {Path(path).stem for path in re.findall(r'\(model\s+"([^"]+)"', board)}
        self.assertIn("AR0234_envelope", models)
        self.assertIn("FPC_22P_P0.5", models)
        mechanical = {path.stem for path in MODELS.glob("*.FCStd")}
        self.assertFalse(models & mechanical, "Mechanical parts belong in the FreeCAD assembly")
