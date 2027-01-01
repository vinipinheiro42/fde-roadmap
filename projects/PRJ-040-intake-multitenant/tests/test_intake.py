from src.intake import Intake


def test_tenant_queue_is_isolated_and_idempotent():
    intake = Intake()
    assert intake.accept("banco-lab", "e1") == "aceito"
    assert intake.accept("banco-lab", "e1") == "duplicado"
    assert intake.accept("seguradora-lab", "e1") == "aceito"
    assert intake.accept("outro", "e2") == "tenant_desconhecido"
    assert intake.drain("banco-lab") == ["e1"]
    assert intake.drain("seguradora-lab") == ["e1"]
