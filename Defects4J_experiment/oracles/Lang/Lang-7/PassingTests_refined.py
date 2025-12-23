import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-7b-bundle"
JVM11 = r"Java\jdk-11\bin\server\jvm.dll"  # ensure Java 11

# Locate the mis-placed helper jar (one level above jpype/__init__.py)
pkg_dir = os.path.dirname(jpype.__file__)  # ...\site-packages\jpype
site_pkgs = os.path.dirname(pkg_dir)  # ...\site-packages
helper_jar = os.path.join(site_pkgs, "org.jpype.jar")
assert os.path.exists(helper_jar), f"Missing helper jar at {helper_jar}"

# Build classpath: bundle classes + all libs + helper jar
cp = [
         os.path.join(BUNDLE, "classes"),
     ] + glob.glob(os.path.join(BUNDLE, "lib", "*.jar"))  # lib may have 0 jars
cp.append(helper_jar)
classpath = os.pathsep.join(cp)

# Start the JVM (pass JDK 11 explicitly)
if not jpype.isJVMStarted():
    jpype.startJVM(
        JVM11,
        "-ea",
        "-Duser.timezone=America/Los_Angeles",
        classpath=classpath,
        convertStrings=True,
    )

# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean
from jpype.types import JChar

# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================

# ==============================================================================

# === injected: results collector (lightweight) ======================
# This header is safe to duplicate; guards avoid redefinition.
if "__JPYPE_REFINED_COLLECTOR__" not in globals():
    __JPYPE_REFINED_COLLECTOR__ = True
    try:
        import os
        import pandas as _pd  # pandas is used if available
    except Exception:
        _pd = None

    if "RESULT_ROWS" not in globals():
        RESULT_ROWS = []  # list of dicts: {"test": ..., "expected": ..., "actual": ...}

    def __record_result__(test_id: str, expected: str, actual):
        # Keep string form of actual so Java objects won't break Excel serialization
        try:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": str(actual)})
        except Exception as _e:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": f"__record_error__: {_e}"})
        # Refresh Excel on every record; safe if file is run block-by-block
        try:
            if _pd is not None:
                _xlsx = os.path.splitext(__file__)[0] + "_results.xlsx"
                _pd.DataFrame(RESULT_ROWS).to_excel(_xlsx, index=False)
        except Exception:
            # Silently ignore if writing fails mid-run; later records will retry.
            pass
# ===================================================================
# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean
from org.apache.commons.lang3.math import NumberUtils


# Handy aliases for casting with JObject
Object = JClass("java.lang.Object")
String = JClass("java.lang.String")
Number = JClass("java.lang.Number")
Double = JClass("java.lang.Double")
Float  = JClass("java.lang.Float")
Integer= JClass("java.lang.Integer")
Long   = JClass("java.lang.Long")
Short  = JClass("java.lang.Short")
Byte   = JClass("java.lang.Byte")
Boolean= JClass("java.lang.Boolean")
Character = JClass("java.lang.Character")
Comparable = JClass("java.lang.Comparable")

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 5006
# --- translated method: test5006 ---
result = oracle_createNumber(NumberUtils, None)
__record_result__('test5006', 'PASSING', result)

# Test 1638
# --- translated method: test1638 ---
byteArray0 = JArray(JByte)(4)
byteArray0[0] = JByte((-1))
byteArray0[1] = JByte((-22))
byteArray0[2] = JByte(57)
byteArray0[3] = JByte((-64))
byte0 = NumberUtils.min(byteArray0)
byte1 = NumberUtils.max(byteArray0)
string0 = None
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1638', 'PASSING', result)

# Test 1191
# --- translated method: test1191 ---
int0 = NumberUtils.toInt(None)
boolean0 = NumberUtils.isDigits(None)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1191', 'PASSING', result)

# Test 12544
# --- translated method: test12544 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test12544', 'PASSING', result)

# Test 4704
# --- translated method: test4704 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test4704', 'PASSING', result)

# Test 1592
# --- translated method: test1592 ---
number0 = NumberUtils.createNumber(None)
shortArray0 = JArray(JShort)(7)
shortArray0[0] = JShort(27899)
shortArray0[1] = JShort((-228))
shortArray0[2] = JShort(1160)
shortArray0[3] = JShort(2004)
shortArray0[4] = JShort(108)
shortArray0[5] = JShort((-2780))
shortArray0[6] = JShort((-63))
short0 = NumberUtils.min(shortArray0)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1592', 'PASSING', result)

# Test 23037
# --- translated method: test23037 ---
string0 = "0D"
result = oracle_createNumber(NumberUtils, "0D")
__record_result__('test23037', 'PASSING', result)

# Test 1655
# --- translated method: test1655 ---
byte0 = NumberUtils.toByte(None)
longArray0 = JArray(JLong)(2)
longArray0[0] = JLong(JByte(0))
longArray0[1] = JLong(JByte(0))
long0 = NumberUtils.min(longArray0)
float0 = NumberUtils.toFloat(None)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1655', 'PASSING', result)

# Test 1102
# --- translated method: test1102 ---
byte0 = NumberUtils.toByte(None)
longArray0 = JArray(JLong)(2)
longArray0[0] = JLong(JByte(0))
longArray0[1] = JLong(JByte(0))
long0 = NumberUtils.min(longArray0)
float0 = NumberUtils.toFloat(None)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1102', 'PASSING', result)

# Test 22404
# --- translated method: test22404 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test22404', 'PASSING', result)

# Test 19802
# --- translated method: test19802 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test19802', 'PASSING', result)

# Test 6684
# --- translated method: test6684 ---
result = oracle_createNumber(NumberUtils, "0")
__record_result__('test6684', 'PASSING', result)

# Test 735
# --- translated method: test735 ---
result = oracle_createNumber(NumberUtils, "0")
__record_result__('test735', 'PASSING', result)

# Test 18307
# --- translated method: test18307 ---
result = oracle_createNumber(NumberUtils, ".1")
__record_result__('test18307', 'PASSING', result)

# Test 17254
# --- translated method: test17254 ---
result = oracle_createNumber(NumberUtils, ".1")
__record_result__('test17254', 'PASSING', result)

# Test 23807
# --- translated method: test23807 ---
result = oracle_createNumber(NumberUtils, ".1")
__record_result__('test23807', 'PASSING', result)

# Test 18209
# --- translated method: test18209 ---
float0 = NumberUtils.FLOAT_ZERO
result = oracle_createNumber(NumberUtils, ".1")
__record_result__('test18209', 'PASSING', result)

# Test 2099
# --- translated method: test2099 ---
short0 = NumberUtils.toShort("i1")
floatArray0 = JArray(JFloat)(4)
floatArray0[0] = JFloat(1.0)
double0 = NumberUtils.max(JDouble(JFloat(1.0)), JDouble(JFloat(1.0)), (-2017.1618669297))
string0 = None
result = oracle_createNumber(NumberUtils, None)
__record_result__('test2099', 'PASSING', result)

# Test 6832
# --- translated method: test6832 ---
intArray0 = JArray(JInt)(6)
intArray0[0] = 2257
intArray0[1] = (-1255)
intArray0[2] = 3801
intArray0[3] = 100
intArray0[4] = 2
intArray0[5] = 1767
int0 = NumberUtils.max(intArray0)
integer0 = Integer(3801)
result = oracle_createNumber(NumberUtils, "0x8")
__record_result__('test6832', 'PASSING', result)

# Test 13378
# --- translated method: test13378 ---
result = oracle_createNumber(NumberUtils, "238")
__record_result__('test13378', 'PASSING', result)

# Test 1511
# --- translated method: test1511 ---
number0 = NumberUtils.createNumber(None)
short0 = NumberUtils.toShort(None, JShort(3201))
double0 = NumberUtils.max(0.0, 619.46, JDouble(JShort(3201)))
shortArray0 = JArray(JShort)(6)
shortArray0[0] = JShort(3201)
shortArray0[1] = JShort(3201)
shortArray0[2] = JShort(3201)
shortArray0[3] = JShort(3201)
shortArray0[4] = JShort(3201)
shortArray0[5] = JShort(48)
short1 = NumberUtils.min(shortArray0)
string0 = "iU/Dfk2U#O7$C:3gUBO"
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1511', 'PASSING', result)

# Test 1193
# --- translated method: test1193 ---
bigInteger0 = NumberUtils.createBigInteger(None)
short0 = JShort(2726)
short1 = NumberUtils.toShort("", JShort(2726))
floatArray0 = JArray(JFloat)(6)
floatArray0[0] = JFloat((-1))
floatArray0[1] = JFloat(JShort(2726))
floatArray0[2] = JFloat((-1))
floatArray0[3] = JFloat((-966))
floatArray0[4] = JFloat(1520.05)
floatArray0[5] = JFloat(1520.05)
float0 = NumberUtils.min(floatArray0)
result = oracle_createNumber(NumberUtils, "0xdef")
__record_result__('test1193', 'PASSING', result)

# Test 4073
# --- translated method: test4073 ---
float0 = NumberUtils.toFloat("pEn0+")
result = oracle_createNumber(NumberUtils, None)
__record_result__('test4073', 'PASSING', result)

# Test 12789
# --- translated method: test12789 ---
string0 = "-0Xe"
result = oracle_createNumber(NumberUtils, "-0Xe")
__record_result__('test12789', 'PASSING', result)

# Test 3998
# --- translated method: test3998 ---
boolean0 = NumberUtils.isNumber(None)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test3998', 'PASSING', result)

# Test 2875
# --- translated method: test2875 ---
boolean0 = NumberUtils.isNumber("")
string0 = "9"
result = oracle_createNumber(NumberUtils, "9")
__record_result__('test2875', 'PASSING', result)

# Test 917
# --- translated method: test917 ---
string0 = "-0x"
intArray0 = JArray(JInt)(5)
intArray0[0] = (-2742)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test917', 'PASSING', result)

# Test 21764
# --- translated method: test21764 ---
string0 = "0Xef"
result = oracle_createNumber(NumberUtils, "0Xef")
__record_result__('test21764', 'PASSING', result)

# Test 10579
# --- translated method: test10579 ---
result = oracle_createNumber(NumberUtils, "3")
__record_result__('test10579', 'PASSING', result)

# Test 1293
# --- translated method: test1293 ---
result = oracle_createNumber(NumberUtils, "0")
__record_result__('test1293', 'PASSING', result)

# Test 2351
# --- translated method: test2351 ---
result = oracle_createNumber(NumberUtils, None)
__record_result__('test2351', 'PASSING', result)

# Test 4122
# --- translated method: test4122 ---
float0 = NumberUtils.createFloat(None)
result = oracle_createNumber(NumberUtils, "4")
__record_result__('test4122', 'PASSING', result)

# Test 21256
# --- translated method: test21256 ---
string0 = "-0"
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test21256', 'PASSING', result)

# Test 4305
# --- translated method: test4305 ---
intArray0 = JArray(JInt)(8)
intArray0[0] = 4
intArray0[1] = (-360)
intArray0[2] = (-187)
intArray0[3] = 100
intArray0[4] = 100
intArray0[5] = 48
intArray0[6] = (-11)
intArray0[7] = 2335
int0 = NumberUtils.min(intArray0)
boolean0 = NumberUtils.isDigits("...")
result = oracle_createNumber(NumberUtils, "0x64")
__record_result__('test4305', 'PASSING', result)

# Test 22236
# --- translated method: test22236 ---
result = oracle_createNumber(NumberUtils, "6.")
__record_result__('test22236', 'PASSING', result)

# Test 12726
# --- translated method: test12726 ---
longArray0 = JArray(JLong)(2)
longArray0[0] = (JLong(-2))
long0 = Long((JLong(-2)))
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test12726', 'PASSING', result)

# Test 3508
# --- translated method: test3508 ---
short0 = NumberUtils.toShort(None)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test3508', 'PASSING', result)

# Test 4588
# --- translated method: test4588 ---
int0 = NumberUtils.toInt(None)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test4588', 'PASSING', result)

# Test 25483
# --- translated method: test25483 ---
string0 = "78"
result = oracle_createNumber(NumberUtils, "78")
__record_result__('test25483', 'PASSING', result)

# Test 16394
# --- translated method: test16394 ---
result = oracle_createNumber(NumberUtils, "78")
__record_result__('test16394', 'PASSING', result)

# Test 1674
# --- translated method: test1674 ---
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1674', 'PASSING', result)

# Test 4893
# --- translated method: test4893 ---
byte0 = JByte(104)
byte1 = NumberUtils.max(JByte((-111)), JByte(16), JByte(104))
shortArray0 = JArray(JShort)(1)
shortArray0[0] = JShort(JByte(104))
short0 = NumberUtils.max(shortArray0)
byte2 = NumberUtils.min(JByte((-111)), JByte((-111)), JByte(69))
string0 = "Threshold must not be negative"
int0 = NumberUtils.toInt("Threshold must not be negative", JInt(JShort(104)))
short1 = NumberUtils.max(shortArray0)
double0 = NumberUtils.toDouble("Threshold must not be negative")
result = oracle_createNumber(NumberUtils, None)
__record_result__('test4893', 'PASSING', result)

# Test 4389
# --- translated method: test4389 ---
byte0 = NumberUtils.toByte("xMk^p")
float0 = NumberUtils.max(JFloat((-2016)), JFloat(0), JFloat((-1385)))
string0 = "b)[+C8?2~]s"
int1 = NumberUtils.toInt("b)[+C8?2~]s")
result = oracle_createNumber(NumberUtils, None)
__record_result__('test4389', 'PASSING', result)

# Test 1794
# --- translated method: test1794 ---
intArray0 = JArray(JInt)(3)
intArray0[0] = 108
number0 = NumberUtils.createNumber("0x1")
int0 = NumberUtils.toInt("0x1", 108)
int1 = NumberUtils.toInt("0x1", 108)
byte0 = NumberUtils.toByte(None)
number1 = NumberUtils.createNumber("0x1")
int2 = NumberUtils.toInt("0x1", 108)
short0 = NumberUtils.max(JShort((-203)), JShort(101), JShort(1027))
number2 = NumberUtils.createNumber(None)
long0 = NumberUtils.createLong(None)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1794', 'PASSING', result)

# Test 5893
# --- translated method: test5893 ---
longArray0 = JArray(JLong)(1)
longArray0[0] = JLong(1)
long0 = NumberUtils.min(longArray0)
byte0 = NumberUtils.max(JByte((-110)), JByte((-110)), JByte(88))
byte1 = Byte(JByte((-110)))
long1 = NumberUtils.toLong("Po")
result = oracle_createNumber(NumberUtils, "-0xdef")
__record_result__('test5893', 'PASSING', result)

# Test 16804
# --- translated method: test16804 ---
number0 = NumberUtils.createNumber("18")
result = oracle_createNumber(NumberUtils, "18")
__record_result__('test16804', 'PASSING', result)

# Test 4296
# --- translated method: test4296 ---
string0 = "-0xdef"
result = oracle_createNumber(NumberUtils, "-0xdef")
__record_result__('test4296', 'PASSING', result)

# Test 15084
# --- translated method: test15084 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test15084', 'PASSING', result)

# Test 14986
# --- translated method: test14986 ---
string0 = "-0"
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test14986', 'PASSING', result)

# Test 17203
# --- translated method: test17203 ---
result = oracle_createNumber(NumberUtils, "1.")
__record_result__('test17203', 'PASSING', result)

# Test 8674
# --- translated method: test8674 ---
floatArray0 = JArray(JFloat)(3)
floatArray0[0] = JFloat(0.0)
floatArray0[1] = (JFloat(-2705.8867))
double0 = NumberUtils.max(JDouble((JFloat(-2705.8867))), JDouble((JFloat(-2705.8867))), 0.0)
result = oracle_createNumber(NumberUtils, "1.")
__record_result__('test8674', 'PASSING', result)

# Test 6117
# --- translated method: test6117 ---
floatArray0 = JArray(JFloat)(3)
floatArray0[0] = JFloat(0.0)
floatArray0[1] = (JFloat(-2705.8867))
floatArray0[2] = (JFloat(-2705.8867))
byte0 = NumberUtils.min(JByte(16), JByte(16), JByte(16))
int0 = NumberUtils.toInt("The Array must not be None")
double0 = NumberUtils.max(462.600820607, 462.600820607, JDouble(JByte(16)))
result = oracle_createNumber(NumberUtils, "1.")
__record_result__('test6117', 'PASSING', result)

# Test 738
# --- translated method: test738 ---
integer0 = NumberUtils.createInteger(None)
int0 = NumberUtils.toInt("")
short0 = NumberUtils.toShort("", JShort(120))
boolean0 = NumberUtils.isDigits("")
result = oracle_createNumber(NumberUtils, None)
__record_result__('test738', 'PASSING', result)

# Test 467
# --- translated method: test467 ---
result = oracle_createNumber(NumberUtils, None)
__record_result__('test467', 'PASSING', result)

# Test 20842
# --- translated method: test20842 ---
result = oracle_createNumber(NumberUtils, "JFloat(-0)")
__record_result__('test20842', 'PASSING', result)

# Test 4483
# --- translated method: test4483 ---
string0 = ".eqL_./"
result = oracle_createNumber(NumberUtils, None)
__record_result__('test4483', 'PASSING', result)

# Test 2739
# --- translated method: test2739 ---
short0 = JShort(411)
short1 = NumberUtils.min(JShort(411), JShort((-184)), JShort(411))
string0 = "7"
result = oracle_createNumber(NumberUtils, "7")
__record_result__('test2739', 'PASSING', result)

# Test 1893
# --- translated method: test1893 ---
number0 = NumberUtils.createNumber(None)
int0 = NumberUtils.toInt("Gk$)]or ?8ys4")
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1893', 'PASSING', result)

# Test 26
# --- translated method: test26 ---
longArray0 = JArray(JLong)(3)
longArray0[0] = JLong(2773)
longArray0[1] = JLong(256)
longArray0[2] = JLong(1)
long0 = NumberUtils.min(longArray0)
bigDecimal0 = NumberUtils.createBigDecimal(None)
float0 = NumberUtils.min(JFloat(0.0), JFloat(JLong(1)), (JFloat(-2568.52)))
long1 = NumberUtils.max(longArray0)
double0 = NumberUtils.max(1.0, JDouble(JLong(2773)), 2170.0)
float1 = NumberUtils.min(JFloat(0.0), (JFloat(-2568.52)), JFloat(JLong(2773)))
short0 = NumberUtils.min(JShort((-515)), JShort(2), JShort((-515)))
number0 = NumberUtils.createNumber(None)
numberUtils0 = NumberUtils()
result = oracle_createNumber(NumberUtils, None)
__record_result__('test26', 'PASSING', result)

# Test 18937
# --- translated method: test18937 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test18937', 'PASSING', result)

# Test 17383
# --- translated method: test17383 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test17383', 'PASSING', result)

# Test 21782
# --- translated method: test21782 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test21782', 'PASSING', result)

# Test 23231
# --- translated method: test23231 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test23231', 'PASSING', result)

# Test 2848
# --- translated method: test2848 ---
#int0 = NumberUtils.max((-2654), 1312, 1312)
short0 = NumberUtils.max(JShort(70), JShort(70), JShort(16))
byte0 = NumberUtils.toByte("l+vba#W.Pl", JByte(31))
result = oracle_createNumber(NumberUtils, None)
__record_result__('test2848', 'PASSING', result)

# Test 18635
# --- translated method: test18635 ---
result = oracle_createNumber(NumberUtils, ".0")
__record_result__('test18635', 'PASSING', result)

# Test 5836
# --- translated method: test5836 ---
result = oracle_createNumber(NumberUtils, None)
__record_result__('test5836', 'PASSING', result)

# Test 21040
# --- translated method: test21040 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test21040', 'PASSING', result)

# Test 7964
# --- translated method: test7964 ---
float0 = NumberUtils.toFloat("N]UB{j|F")
result = oracle_createNumber(NumberUtils, "0Xef")
__record_result__('test7964', 'PASSING', result)

# Test 5903
# --- translated method: test5903 ---
result = oracle_createNumber(NumberUtils, "3")
__record_result__('test5903', 'PASSING', result)

# Test 5691
# --- translated method: test5691 ---
result = oracle_createNumber(NumberUtils, "3")
__record_result__('test5691', 'PASSING', result)

# Test 3000
# --- translated method: test3000 ---
byteArray0 = JArray(JByte)(3)
byteArray0[1] = JByte((-30))
byteArray0[2] = JByte((-90))
boolean0 = NumberUtils.isDigits(None)
short0 = NumberUtils.toShort(None)
boolean1 = NumberUtils.isNumber("|)F.")
result = oracle_createNumber(NumberUtils, "-0X3")
__record_result__('test3000', 'PASSING', result)

# Test 2927
# --- translated method: test2927 ---
result = oracle_createNumber(NumberUtils, "3")
__record_result__('test2927', 'PASSING', result)

# Test 697
# --- translated method: test697 ---
string0 = "5"
result = oracle_createNumber(NumberUtils, "5")
__record_result__('test697', 'PASSING', result)

# Test 1703
# --- translated method: test1703 ---
shortArray0 = JArray(JShort)(4)
shortArray0[0] = JShort(0)
shortArray0[1] = JShort((-1305))
result = oracle_createNumber(NumberUtils, "9")
__record_result__('test1703', 'PASSING', result)

# Test 1201
# --- translated method: test1201 ---
short0 = NumberUtils.min(JShort(377), JShort(2708), JShort(377))
int0 = NumberUtils.toInt("~X&GZ= $^pe3^nQ'(")
boolean0 = NumberUtils.isNumber("~X&GZ= $^pe3^nQ'(")
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1201', 'PASSING', result)

# Test 1868
# --- translated method: test1868 ---
byteArray0 = JArray(JByte)(1)
byteArray0[0] = JByte((-1))
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1868', 'PASSING', result)

# Test 16412
# --- translated method: test16412 ---
byte0 = NumberUtils.toByte(None)
result = oracle_createNumber(NumberUtils, "-0xd3")
__record_result__('test16412', 'PASSING', result)

# Test 8314
# --- translated method: test8314 ---
numberUtils0 = NumberUtils()
short0 = Short(JShort(numberUtils0.BYTE_ZERO))
short1 = NumberUtils.min(JShort((-1214)), JShort((-5285)), JShort(69))
byte0 = NumberUtils.toByte(None)
result = oracle_createNumber(NumberUtils, "-0xd3")
__record_result__('test8314', 'PASSING', result)

# Test 1718
# --- translated method: test1718 ---
boolean0 = NumberUtils.isNumber("-0X")
byte0 = NumberUtils.toByte("-0X")
result = oracle_createNumber(NumberUtils, None)
__record_result__('test1718', 'PASSING', result)

# Test 13458
# --- translated method: test13458 ---
result = oracle_createNumber(NumberUtils, "-0xe")
__record_result__('test13458', 'PASSING', result)

# Test 20051
# --- translated method: test20051 ---
result = oracle_createNumber(NumberUtils, "-0xe")
__record_result__('test20051', 'PASSING', result)

# Test 22092
# --- translated method: test22092 ---
result = oracle_createNumber(NumberUtils, "-0xe")
__record_result__('test22092', 'PASSING', result)

# Test 22120
# --- translated method: test22120 ---
result = oracle_createNumber(NumberUtils, "0D")
__record_result__('test22120', 'PASSING', result)

# Test 4656
# --- translated method: test4656 ---
int0 = NumberUtils.toInt("^?fu-_p>:A")
string0 = None
result = oracle_createNumber(NumberUtils, None)
__record_result__('test4656', 'PASSING', result)

# Test 6
# --- translated method: test6 ---
numberUtils0 = NumberUtils()
string0 = "A blank string is not a valid number"
float0 = NumberUtils.toFloat("A blank string is not a valid number")
shortArray0 = JArray(JByte)(1)
string1 = None
result = oracle_createNumber(NumberUtils, None)
__record_result__('test6', 'PASSING', result)

# Test 17452
# --- translated method: test17452 ---
result = oracle_createNumber(NumberUtils, ".3")
__record_result__('test17452', 'PASSING', result)

# Test 3512
# --- translated method: test3512 ---
result = oracle_createNumber(NumberUtils, ".3")
__record_result__('test3512', 'PASSING', result)

# Test 1681
# --- translated method: test1681 ---
numberUtils0 = NumberUtils()
result = oracle_createNumber(NumberUtils, ".3")
__record_result__('test1681', 'PASSING', result)

# Test 21819
# --- translated method: test21819 ---
integer0 = NumberUtils.INTEGER_ONE
string0 = "i`eG[gPi'aJdf>XMwf"
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test21819', 'PASSING', result)

# Test 8876
# --- translated method: test8876 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test8876', 'PASSING', result)

# Test 14064
# --- translated method: test14064 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test14064', 'PASSING', result)

# Test 6692
# --- translated method: test6692 ---
number0 = NumberUtils.createNumber(None)
double0 = NumberUtils.toDouble("-0XThe rray must not be None", 2550.138)
result = oracle_createNumber(NumberUtils, None)
__record_result__('test6692', 'PASSING', result)

# Test 4813
# --- translated method: test4813 ---
result = oracle_createNumber(NumberUtils, None)
__record_result__('test4813', 'PASSING', result)

# Test 3845
# --- translated method: test3845 ---
numberUtils0 = NumberUtils()
result = oracle_createNumber(NumberUtils, "4")
__record_result__('test3845', 'PASSING', result)

# Test 15093
# --- translated method: test15093 ---
result = oracle_createNumber(NumberUtils, "1")
__record_result__('test15093', 'PASSING', result)

# Test 14296
# --- translated method: test14296 ---
byte0 = NumberUtils.toByte("ef", JByte((-11)))
result = oracle_createNumber(NumberUtils, "1")
__record_result__('test14296', 'PASSING', result)
