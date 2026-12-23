import matplotlib.pyplot as plt
import pytest

from zefir.plotting import (
    Animation, canvas_cm, course_style, decimal, figure_cm, figure_language, find_ffmpeg, tr,
)


def test_course_style_is_temporary():
    before = plt.rcParams["font.size"]
    with course_style(font_size=before + 3):
        assert plt.rcParams["font.size"] == before + 3
    assert plt.rcParams["font.size"] == before


def test_unknown_setting_is_refused():
    with pytest.raises(KeyError):
        with course_style(not_a_setting=1):
            pass


def test_figure_size_in_centimetres():
    fig = figure_cm(25.4, 12.7)
    assert fig.get_size_inches().tolist() == pytest.approx([10, 5])
    plt.close(fig)


def test_canvas_is_in_centimetres_from_the_top():
    fig, ax = canvas_cm(12, 6)
    assert ax.get_xlim() == (0, 12) and ax.get_ylim() == (6, 0)
    assert fig.get_size_inches()[0] * fig.dpi == pytest.approx(2400, rel=0.01)
    plt.close(fig)


def test_animation_writes_video_and_final_image(tmp_path):
    try:
        find_ffmpeg()
    except RuntimeError as error:
        pytest.skip(str(error))
    fig = figure_cm(4, 3, dpi=60)
    line, = fig.add_subplot().plot([0, 1], [0, 0])
    drawn = []
    animation = Animation(fig, lambda k: (drawn.append(k), line.set_ydata([0, k])), 5, hold=0.2, still=2)
    animation.save(tmp_path / "test.mp4")
    assert drawn == [0, 1, 2, 3, 4, 2]
    assert (tmp_path / "test.mp4").stat().st_size > 0
    assert (tmp_path / "test.png").stat().st_size > 0
    plt.close(fig)


def test_figure_language():
    assert (tr("choc", "shock"), decimal("0.5")) == ("choc", "0,5")
    with figure_language("en"):
        assert (tr("choc", "shock"), decimal("0.5")) == ("shock", "0.5")
    assert tr("choc", "shock") == "choc"
