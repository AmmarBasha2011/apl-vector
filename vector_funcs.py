"""مولّد تلقائياً — مكتبة vector لـ APL.

مكتبة vector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VECTOR_FUNCS = {
    "فيكتور_باكيندس_اوكوارد_كونستروكتورس_اري": "vector.backends.awkward_constructors.Array",
    "فيكتور_باكيندس_اوكوارد_كونستروكتورس_اضمم": "vector.backends.awkward_constructors.zip",
    "فيكتور_باكيندس_سيمبي_ازيموثال_سيمبي": "vector.backends.sympy.AzimuthalSympy",
    "فيكتور_باكيندس_سيمبي_ازيموثال_سيمبي_XY": "vector.backends.sympy.AzimuthalSympyXY",
    "فيكتور_باكيندس_سيمبي_ازيموثال_سيمبي_رهو_في": "vector.backends.sympy.AzimuthalSympyRhoPhi",
    "فيكتور_باكيندس_سيمبي_تيمبورال_سيمبي": "vector.backends.sympy.TemporalSympy",
    "فيكتور_باكيندس_سيمبي_تيمبورال_سيمبي_T": "vector.backends.sympy.TemporalSympyT",
    "فيكتور_باكيندس_سيمبي_تيمبورال_سيمبي_تاو": "vector.backends.sympy.TemporalSympyTau",
    "فيكتور_باكيندس_سيمبي_فيكتور_سيمبي": "vector.backends.sympy.VectorSympy",
    "فيكتور_باكيندس_سيمبي_فيكتور_سيمبي_2_D": "vector.backends.sympy.VectorSympy2D",
    "فيكتور_باكيندس_سيمبي_فيكتور_سيمبي_3_D": "vector.backends.sympy.VectorSympy3D",
    "فيكتور_باكيندس_سيمبي_فيكتور_سيمبي_4_D": "vector.backends.sympy.VectorSympy4D",
    "فيكتور_باكيندس_سيمبي_كورديناتيس_سيمبي": "vector.backends.sympy.CoordinatesSympy",
    "فيكتور_باكيندس_سيمبي_لونجيتودينال_سيمبي": "vector.backends.sympy.LongitudinalSympy",
    "فيكتور_باكيندس_سيمبي_لونجيتودينال_سيمبي_Z": "vector.backends.sympy.LongitudinalSympyZ",
    "فيكتور_باكيندس_سيمبي_لونجيتودينال_سيمبي_ثيتا": "vector.backends.sympy.LongitudinalSympyTheta",
    "فيكتور_باكيندس_سيمبي_لونجيتودينال_سيمبي_يتا": "vector.backends.sympy.LongitudinalSympyEta",
    "فيكتور_باكيندس_سيمبي_مومينتوم_سيمبي_2_D": "vector.backends.sympy.MomentumSympy2D",
    "فيكتور_باكيندس_سيمبي_مومينتوم_سيمبي_3_D": "vector.backends.sympy.MomentumSympy3D",
    "فيكتور_باكيندس_سيمبي_مومينتوم_سيمبي_4_D": "vector.backends.sympy.MomentumSympy4D",
    "فيكتور_باكيندس_نومبي_اري": "vector.backends.numpy.array",
    "فيكتور_باكيندس_نومبي_ازيموثال_نومبي": "vector.backends.numpy.AzimuthalNumpy",
    "فيكتور_باكيندس_نومبي_ازيموثال_نومبي_XY": "vector.backends.numpy.AzimuthalNumpyXY",
    "فيكتور_باكيندس_نومبي_ازيموثال_نومبي_رهو_في": "vector.backends.numpy.AzimuthalNumpyRhoPhi",
    "فيكتور_باكيندس_نومبي_تيمبورال_نومبي": "vector.backends.numpy.TemporalNumpy",
    "فيكتور_باكيندس_نومبي_تيمبورال_نومبي_T": "vector.backends.numpy.TemporalNumpyT",
    "فيكتور_باكيندس_نومبي_تيمبورال_نومبي_تاو": "vector.backends.numpy.TemporalNumpyTau",
    "فيكتور_باكيندس_نومبي_جلب_عنصر": "vector.backends.numpy.GetItem",
    "فيكتور_باكيندس_نومبي_فيكتور_نومبي": "vector.backends.numpy.VectorNumpy",
    "فيكتور_باكيندس_نومبي_فيكتور_نومبي_2_D": "vector.backends.numpy.VectorNumpy2D",
    "فيكتور_باكيندس_نومبي_فيكتور_نومبي_3_D": "vector.backends.numpy.VectorNumpy3D",
    "فيكتور_باكيندس_نومبي_فيكتور_نومبي_4_D": "vector.backends.numpy.VectorNumpy4D",
    "فيكتور_باكيندس_نومبي_فيكتور_نومبي_الكلوس": "vector.backends.numpy.VectorNumpy.allclose",
    "فيكتور_باكيندس_نومبي_فيكتور_نومبي_مجموع": "vector.backends.numpy.VectorNumpy.sum",
    "فيكتور_باكيندس_نومبي_كورديناتيس_نومبي": "vector.backends.numpy.CoordinatesNumpy",
    "فيكتور_باكيندس_نومبي_لونجيتودينال_نومبي": "vector.backends.numpy.LongitudinalNumpy",
    "فيكتور_باكيندس_نومبي_لونجيتودينال_نومبي_Z": "vector.backends.numpy.LongitudinalNumpyZ",
    "فيكتور_باكيندس_نومبي_لونجيتودينال_نومبي_ثيتا": "vector.backends.numpy.LongitudinalNumpyTheta",
    "فيكتور_باكيندس_نومبي_لونجيتودينال_نومبي_يتا": "vector.backends.numpy.LongitudinalNumpyEta",
    "فيكتور_باكيندس_نومبي_مومينتوم_نومبي_2_D": "vector.backends.numpy.MomentumNumpy2D",
    "فيكتور_باكيندس_نومبي_مومينتوم_نومبي_3_D": "vector.backends.numpy.MomentumNumpy3D",
    "فيكتور_باكيندس_نومبي_مومينتوم_نومبي_4_D": "vector.backends.numpy.MomentumNumpy4D",
    "فيكتور_باكيندس_وبجيكت_ازيموثال_وبجيكت": "vector.backends.object.AzimuthalObject",
    "فيكتور_باكيندس_وبجيكت_ازيموثال_وبجيكت_XY": "vector.backends.object.AzimuthalObjectXY",
    "فيكتور_باكيندس_وبجيكت_ازيموثال_وبجيكت_رهو_في": "vector.backends.object.AzimuthalObjectRhoPhi",
    "فيكتور_باكيندس_وبجيكت_تيمبورال_وبجيكت": "vector.backends.object.TemporalObject",
    "فيكتور_باكيندس_وبجيكت_تيمبورال_وبجيكت_T": "vector.backends.object.TemporalObjectT",
    "فيكتور_باكيندس_وبجيكت_تيمبورال_وبجيكت_تاو": "vector.backends.object.TemporalObjectTau",
    "فيكتور_باكيندس_وبجيكت_صف_T": "vector.backends.object.TupleT",
    "فيكتور_باكيندس_وبجيكت_صف_XY": "vector.backends.object.TupleXY",
    "فيكتور_باكيندس_وبجيكت_صف_Z": "vector.backends.object.TupleZ",
    "فيكتور_باكيندس_وبجيكت_صف_تاو": "vector.backends.object.TupleTau",
    "فيكتور_باكيندس_وبجيكت_صف_ثيتا": "vector.backends.object.TupleTheta",
    "فيكتور_باكيندس_وبجيكت_صف_رهو_في": "vector.backends.object.TupleRhoPhi",
    "فيكتور_باكيندس_وبجيكت_صف_يتا": "vector.backends.object.TupleEta",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت": "vector.backends.object.VectorObject",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_2_D": "vector.backends.object.VectorObject2D",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_2_D_فروم_رهوفي": "vector.backends.object.VectorObject2D.from_rhophi",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_2_D_فروم_كسي": "vector.backends.object.VectorObject2D.from_xy",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D": "vector.backends.object.VectorObject3D",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_رهوفيتا": "vector.backends.object.VectorObject3D.from_rhophieta",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_رهوفيثيتا": "vector.backends.object.VectorObject3D.from_rhophitheta",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_رهوفيز": "vector.backends.object.VectorObject3D.from_rhophiz",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_كسيتا": "vector.backends.object.VectorObject3D.from_xyeta",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_كسيثيتا": "vector.backends.object.VectorObject3D.from_xytheta",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_كسيز": "vector.backends.object.VectorObject3D.from_xyz",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D": "vector.backends.object.VectorObject4D",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيتات": "vector.backends.object.VectorObject4D.from_rhophietat",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيتاتاو": "vector.backends.object.VectorObject4D.from_rhophietatau",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيثيتات": "vector.backends.object.VectorObject4D.from_rhophithetat",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيثيتاتاو": "vector.backends.object.VectorObject4D.from_rhophithetatau",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيزت": "vector.backends.object.VectorObject4D.from_rhophizt",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيزتاو": "vector.backends.object.VectorObject4D.from_rhophiztau",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيتات": "vector.backends.object.VectorObject4D.from_xyetat",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيتاتاو": "vector.backends.object.VectorObject4D.from_xyetatau",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيثيتات": "vector.backends.object.VectorObject4D.from_xythetat",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيثيتاتاو": "vector.backends.object.VectorObject4D.from_xythetatau",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيزت": "vector.backends.object.VectorObject4D.from_xyzt",
    "فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيزتاو": "vector.backends.object.VectorObject4D.from_xyztau",
    "فيكتور_باكيندس_وبجيكت_كورديناتيس_وبجيكت": "vector.backends.object.CoordinatesObject",
    "فيكتور_باكيندس_وبجيكت_لونجيتودينال_وبجيكت": "vector.backends.object.LongitudinalObject",
    "فيكتور_باكيندس_وبجيكت_لونجيتودينال_وبجيكت_Z": "vector.backends.object.LongitudinalObjectZ",
    "فيكتور_باكيندس_وبجيكت_لونجيتودينال_وبجيكت_ثيتا": "vector.backends.object.LongitudinalObjectTheta",
    "فيكتور_باكيندس_وبجيكت_لونجيتودينال_وبجيكت_يتا": "vector.backends.object.LongitudinalObjectEta",
    "فيكتور_باكيندس_وبجيكت_مومينتوم_وبجيكت_2_D": "vector.backends.object.MomentumObject2D",
    "فيكتور_باكيندس_وبجيكت_مومينتوم_وبجيكت_3_D": "vector.backends.object.MomentumObject3D",
    "فيكتور_باكيندس_وبجيكت_مومينتوم_وبجيكت_4_D": "vector.backends.object.MomentumObject4D",
    "فيكتور_باكيندس_وبجيكت_وبج": "vector.backends.object.obj",
    "فيكتور_ريجيستير_اوكوارد": "vector.register_awkward",
    "فيكتور_ريجيستير_نومبا": "vector.register_numba",
}

VECTOR_CONSTS = {
}

IMPORT_MODULES = ['vector', 'vector.backends.awkward_constructors', 'vector.backends.numpy', 'vector.backends.object', 'vector.backends.sympy']
IMPORT_CHECK = r"(?<![\w.])(?:vector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VECTOR_HELP = [
    "# vector - مكتبة vector للغة APL",
]

_VECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VECTOR_CONSTS:
        return VECTOR_CONSTS[word]
    if word in VECTOR_FUNCS:
        return VECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VECTOR_TOKEN.sub(_vector_replace, text)
