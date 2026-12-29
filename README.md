Last updated: 2026-12-06

# مكتبة vector للغة APL

مكتبة vector للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vector`.

## التثبيت

```
عمار مكتبة تحميل vector
```

أو من داخل مشروعك:

```apl
استورد vector
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vector`، فلازم تكون متسطبة:

```
pip install vector
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 90، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيكتور_باكيندس_اوكوارد_كونستروكتورس_اري` | `vector.backends.awkward_constructors.Array` | دالة |
| `فيكتور_باكيندس_اوكوارد_كونستروكتورس_اضمم` | `vector.backends.awkward_constructors.zip` | دالة |
| `فيكتور_باكيندس_سيمبي_ازيموثال_سيمبي` | `vector.backends.sympy.AzimuthalSympy` | دالة |
| `فيكتور_باكيندس_سيمبي_ازيموثال_سيمبي_XY` | `vector.backends.sympy.AzimuthalSympyXY` | دالة |
| `فيكتور_باكيندس_سيمبي_ازيموثال_سيمبي_رهو_في` | `vector.backends.sympy.AzimuthalSympyRhoPhi` | دالة |
| `فيكتور_باكيندس_سيمبي_تيمبورال_سيمبي` | `vector.backends.sympy.TemporalSympy` | دالة |
| `فيكتور_باكيندس_سيمبي_تيمبورال_سيمبي_T` | `vector.backends.sympy.TemporalSympyT` | دالة |
| `فيكتور_باكيندس_سيمبي_تيمبورال_سيمبي_تاو` | `vector.backends.sympy.TemporalSympyTau` | دالة |
| `فيكتور_باكيندس_سيمبي_فيكتور_سيمبي` | `vector.backends.sympy.VectorSympy` | دالة |
| `فيكتور_باكيندس_سيمبي_فيكتور_سيمبي_2_D` | `vector.backends.sympy.VectorSympy2D` | دالة |
| `فيكتور_باكيندس_سيمبي_فيكتور_سيمبي_3_D` | `vector.backends.sympy.VectorSympy3D` | دالة |
| `فيكتور_باكيندس_سيمبي_فيكتور_سيمبي_4_D` | `vector.backends.sympy.VectorSympy4D` | دالة |
| `فيكتور_باكيندس_سيمبي_كورديناتيس_سيمبي` | `vector.backends.sympy.CoordinatesSympy` | دالة |
| `فيكتور_باكيندس_سيمبي_لونجيتودينال_سيمبي` | `vector.backends.sympy.LongitudinalSympy` | دالة |
| `فيكتور_باكيندس_سيمبي_لونجيتودينال_سيمبي_Z` | `vector.backends.sympy.LongitudinalSympyZ` | دالة |
| `فيكتور_باكيندس_سيمبي_لونجيتودينال_سيمبي_ثيتا` | `vector.backends.sympy.LongitudinalSympyTheta` | دالة |
| `فيكتور_باكيندس_سيمبي_لونجيتودينال_سيمبي_يتا` | `vector.backends.sympy.LongitudinalSympyEta` | دالة |
| `فيكتور_باكيندس_سيمبي_مومينتوم_سيمبي_2_D` | `vector.backends.sympy.MomentumSympy2D` | دالة |
| `فيكتور_باكيندس_سيمبي_مومينتوم_سيمبي_3_D` | `vector.backends.sympy.MomentumSympy3D` | دالة |
| `فيكتور_باكيندس_سيمبي_مومينتوم_سيمبي_4_D` | `vector.backends.sympy.MomentumSympy4D` | دالة |
| `فيكتور_باكيندس_نومبي_اري` | `vector.backends.numpy.array` | دالة |
| `فيكتور_باكيندس_نومبي_ازيموثال_نومبي` | `vector.backends.numpy.AzimuthalNumpy` | دالة |
| `فيكتور_باكيندس_نومبي_ازيموثال_نومبي_XY` | `vector.backends.numpy.AzimuthalNumpyXY` | دالة |
| `فيكتور_باكيندس_نومبي_ازيموثال_نومبي_رهو_في` | `vector.backends.numpy.AzimuthalNumpyRhoPhi` | دالة |
| `فيكتور_باكيندس_نومبي_تيمبورال_نومبي` | `vector.backends.numpy.TemporalNumpy` | دالة |
| `فيكتور_باكيندس_نومبي_تيمبورال_نومبي_T` | `vector.backends.numpy.TemporalNumpyT` | دالة |
| `فيكتور_باكيندس_نومبي_تيمبورال_نومبي_تاو` | `vector.backends.numpy.TemporalNumpyTau` | دالة |
| `فيكتور_باكيندس_نومبي_جلب_عنصر` | `vector.backends.numpy.GetItem` | دالة |
| `فيكتور_باكيندس_نومبي_فيكتور_نومبي` | `vector.backends.numpy.VectorNumpy` | دالة |
| `فيكتور_باكيندس_نومبي_فيكتور_نومبي_2_D` | `vector.backends.numpy.VectorNumpy2D` | دالة |
| `فيكتور_باكيندس_نومبي_فيكتور_نومبي_3_D` | `vector.backends.numpy.VectorNumpy3D` | دالة |
| `فيكتور_باكيندس_نومبي_فيكتور_نومبي_4_D` | `vector.backends.numpy.VectorNumpy4D` | دالة |
| `فيكتور_باكيندس_نومبي_فيكتور_نومبي_الكلوس` | `vector.backends.numpy.VectorNumpy.allclose` | دالة |
| `فيكتور_باكيندس_نومبي_فيكتور_نومبي_مجموع` | `vector.backends.numpy.VectorNumpy.sum` | دالة |
| `فيكتور_باكيندس_نومبي_كورديناتيس_نومبي` | `vector.backends.numpy.CoordinatesNumpy` | دالة |
| `فيكتور_باكيندس_نومبي_لونجيتودينال_نومبي` | `vector.backends.numpy.LongitudinalNumpy` | دالة |
| `فيكتور_باكيندس_نومبي_لونجيتودينال_نومبي_Z` | `vector.backends.numpy.LongitudinalNumpyZ` | دالة |
| `فيكتور_باكيندس_نومبي_لونجيتودينال_نومبي_ثيتا` | `vector.backends.numpy.LongitudinalNumpyTheta` | دالة |
| `فيكتور_باكيندس_نومبي_لونجيتودينال_نومبي_يتا` | `vector.backends.numpy.LongitudinalNumpyEta` | دالة |
| `فيكتور_باكيندس_نومبي_مومينتوم_نومبي_2_D` | `vector.backends.numpy.MomentumNumpy2D` | دالة |
| `فيكتور_باكيندس_نومبي_مومينتوم_نومبي_3_D` | `vector.backends.numpy.MomentumNumpy3D` | دالة |
| `فيكتور_باكيندس_نومبي_مومينتوم_نومبي_4_D` | `vector.backends.numpy.MomentumNumpy4D` | دالة |
| `فيكتور_باكيندس_وبجيكت_ازيموثال_وبجيكت` | `vector.backends.object.AzimuthalObject` | دالة |
| `فيكتور_باكيندس_وبجيكت_ازيموثال_وبجيكت_XY` | `vector.backends.object.AzimuthalObjectXY` | دالة |
| `فيكتور_باكيندس_وبجيكت_ازيموثال_وبجيكت_رهو_في` | `vector.backends.object.AzimuthalObjectRhoPhi` | دالة |
| `فيكتور_باكيندس_وبجيكت_تيمبورال_وبجيكت` | `vector.backends.object.TemporalObject` | دالة |
| `فيكتور_باكيندس_وبجيكت_تيمبورال_وبجيكت_T` | `vector.backends.object.TemporalObjectT` | دالة |
| `فيكتور_باكيندس_وبجيكت_تيمبورال_وبجيكت_تاو` | `vector.backends.object.TemporalObjectTau` | دالة |
| `فيكتور_باكيندس_وبجيكت_صف_T` | `vector.backends.object.TupleT` | دالة |
| `فيكتور_باكيندس_وبجيكت_صف_XY` | `vector.backends.object.TupleXY` | دالة |
| `فيكتور_باكيندس_وبجيكت_صف_Z` | `vector.backends.object.TupleZ` | دالة |
| `فيكتور_باكيندس_وبجيكت_صف_تاو` | `vector.backends.object.TupleTau` | دالة |
| `فيكتور_باكيندس_وبجيكت_صف_ثيتا` | `vector.backends.object.TupleTheta` | دالة |
| `فيكتور_باكيندس_وبجيكت_صف_رهو_في` | `vector.backends.object.TupleRhoPhi` | دالة |
| `فيكتور_باكيندس_وبجيكت_صف_يتا` | `vector.backends.object.TupleEta` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت` | `vector.backends.object.VectorObject` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_2_D` | `vector.backends.object.VectorObject2D` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_2_D_فروم_رهوفي` | `vector.backends.object.VectorObject2D.from_rhophi` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_2_D_فروم_كسي` | `vector.backends.object.VectorObject2D.from_xy` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D` | `vector.backends.object.VectorObject3D` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_رهوفيتا` | `vector.backends.object.VectorObject3D.from_rhophieta` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_رهوفيثيتا` | `vector.backends.object.VectorObject3D.from_rhophitheta` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_رهوفيز` | `vector.backends.object.VectorObject3D.from_rhophiz` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_كسيتا` | `vector.backends.object.VectorObject3D.from_xyeta` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_كسيثيتا` | `vector.backends.object.VectorObject3D.from_xytheta` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_3_D_فروم_كسيز` | `vector.backends.object.VectorObject3D.from_xyz` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D` | `vector.backends.object.VectorObject4D` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيتات` | `vector.backends.object.VectorObject4D.from_rhophietat` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيتاتاو` | `vector.backends.object.VectorObject4D.from_rhophietatau` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيثيتات` | `vector.backends.object.VectorObject4D.from_rhophithetat` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيثيتاتاو` | `vector.backends.object.VectorObject4D.from_rhophithetatau` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيزت` | `vector.backends.object.VectorObject4D.from_rhophizt` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_رهوفيزتاو` | `vector.backends.object.VectorObject4D.from_rhophiztau` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيتات` | `vector.backends.object.VectorObject4D.from_xyetat` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيتاتاو` | `vector.backends.object.VectorObject4D.from_xyetatau` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيثيتات` | `vector.backends.object.VectorObject4D.from_xythetat` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيثيتاتاو` | `vector.backends.object.VectorObject4D.from_xythetatau` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيزت` | `vector.backends.object.VectorObject4D.from_xyzt` | دالة |
| `فيكتور_باكيندس_وبجيكت_فيكتور_وبجيكت_4_D_فروم_كسيزتاو` | `vector.backends.object.VectorObject4D.from_xyztau` | دالة |
| `فيكتور_باكيندس_وبجيكت_كورديناتيس_وبجيكت` | `vector.backends.object.CoordinatesObject` | دالة |
| `فيكتور_باكيندس_وبجيكت_لونجيتودينال_وبجيكت` | `vector.backends.object.LongitudinalObject` | دالة |
| `فيكتور_باكيندس_وبجيكت_لونجيتودينال_وبجيكت_Z` | `vector.backends.object.LongitudinalObjectZ` | دالة |
| `فيكتور_باكيندس_وبجيكت_لونجيتودينال_وبجيكت_ثيتا` | `vector.backends.object.LongitudinalObjectTheta` | دالة |
| `فيكتور_باكيندس_وبجيكت_لونجيتودينال_وبجيكت_يتا` | `vector.backends.object.LongitudinalObjectEta` | دالة |
| `فيكتور_باكيندس_وبجيكت_مومينتوم_وبجيكت_2_D` | `vector.backends.object.MomentumObject2D` | دالة |
| `فيكتور_باكيندس_وبجيكت_مومينتوم_وبجيكت_3_D` | `vector.backends.object.MomentumObject3D` | دالة |
| `فيكتور_باكيندس_وبجيكت_مومينتوم_وبجيكت_4_D` | `vector.backends.object.MomentumObject4D` | دالة |
| `فيكتور_باكيندس_وبجيكت_وبج` | `vector.backends.object.obj` | دالة |
| `فيكتور_ريجيستير_اوكوارد` | `vector.register_awkward` | دالة |
| `فيكتور_ريجيستير_نومبا` | `vector.register_numba` | دالة |
