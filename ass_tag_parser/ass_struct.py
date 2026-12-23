from dataclasses import dataclass, field

from ass_tag_parser.common import Meta
from ass_tag_parser.draw_struct import AssDrawCmd


class AssItem:
    meta: Meta | None = None


class AssTag(AssItem):
    pass


@dataclass
class AssTagComment(AssTag):
    text: str


@dataclass
class AssTagBold(AssTag):
    enabled: bool | None = None
    weight: int | None = None


@dataclass
class AssTagItalic(AssTag):
    enabled: bool | None = None


@dataclass
class AssTagUnderline(AssTag):
    enabled: bool | None = None


@dataclass
class AssTagStrikeout(AssTag):
    enabled: bool | None = None


@dataclass
class AssTagBorder(AssTag):
    size: float | None = None


@dataclass
class AssTagXBorder(AssTag):
    size: float | None = None


@dataclass
class AssTagYBorder(AssTag):
    size: float | None = None


@dataclass
class AssTagShadow(AssTag):
    size: float | None = None


@dataclass
class AssTagXShadow(AssTag):
    size: float | None = None


@dataclass
class AssTagYShadow(AssTag):
    size: float | None = None


@dataclass
class AssTagBlurEdges(AssTag):
    times: float | None = None


@dataclass
class AssTagBlurEdgesGauss(AssTag):
    weight: float | None = None


@dataclass
class AssTagFontName(AssTag):
    name: str | None = None


@dataclass
class AssTagFontEncoding(AssTag):
    encoding: int | None = None


@dataclass
class AssTagFontSize(AssTag):
    size: float | None = None


@dataclass
class AssTagFontXScale(AssTag):
    scale: float | None = None


@dataclass
class AssTagFontYScale(AssTag):
    scale: float | None = None


@dataclass
class AssTagLetterSpacing(AssTag):
    spacing: float | None = None


@dataclass
class AssTagMove(AssTag):
    x1: float
    y1: float
    x2: float
    y2: float
    time1: float | None = None
    time2: float | None = None


@dataclass
class AssTagPosition(AssTag):
    x: float | None = None
    y: float | None = None


@dataclass
class AssTagRotationOrigin(AssTag):
    x: float | None = None
    y: float | None = None


@dataclass
class AssTagXRotation(AssTag):
    angle: float | None = None


@dataclass
class AssTagYRotation(AssTag):
    angle: float | None = None


@dataclass
class AssTagZRotation(AssTag):
    angle: float | None = None
    short: bool = False


@dataclass
class AssTagAlignment(AssTag):
    alignment: int | None = None
    legacy: bool = False


@dataclass
class AssTagResetStyle(AssTag):
    style: str | None = None


@dataclass
class AssTagKaraoke(AssTag):
    duration: float
    karaoke_type: int


@dataclass
class AssTagColor(AssTag):
    red: int | None
    green: int | None
    blue: int | None
    target: int
    short: bool = False


@dataclass
class AssTagAlpha(AssTag):
    value: int | None
    target: int


@dataclass
class AssTagWrapStyle(AssTag):
    style: int


@dataclass
class AssTagFade(AssTag):
    time1: float
    time2: float


@dataclass
class AssTagFadeComplex(AssTag):
    alpha1: int
    alpha2: int
    alpha3: int
    time1: float
    time2: float
    time3: float
    time4: float


@dataclass
class AssTagXShear(AssTag):
    value: float | None = None


@dataclass
class AssTagYShear(AssTag):
    value: float | None = None


@dataclass
class AssTagAnimation(AssTag):
    tags: list[AssTag]
    time1: float | None = None
    time2: float | None = None
    acceleration: float | None = None


@dataclass
class AssTagBaselineOffset(AssTag):
    y: float


@dataclass
class AssTagDraw(AssTag):
    scale: int
    path: list[AssDrawCmd] = field(default_factory=list)


@dataclass
class AssTagClipRectangle(AssTag):
    x1: float
    y1: float
    x2: float
    y2: float
    inverse: bool


@dataclass
class AssTagClipVector(AssTag):
    scale: int | None
    path: list[AssDrawCmd]
    inverse: bool


@dataclass
class AssTagListOpening(AssItem):
    pass


@dataclass
class AssTagListEnding(AssItem):
    pass


@dataclass
class AssText(AssItem):
    text: str
