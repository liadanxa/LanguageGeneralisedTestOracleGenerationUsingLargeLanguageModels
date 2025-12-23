
import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-16b-bundle"
JVM11  = r"Java\jdk-11\bin\server\jvm.dll"  # ensure Java 11

# Locate the mis-placed helper jar (one level above jpype/__init__.py)
pkg_dir   = os.path.dirname(jpype.__file__)                      # ...\site-packages\jpype
site_pkgs = os.path.dirname(pkg_dir)                             # ...\site-packages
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
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte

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
# Test 15483
# --- translated method: test15483 ---
result = oracle_createNumber(NumberUtils, "0")
__record_result__('test15483', 'PASSING', result)

# Test 15879
# --- translated method: test15879 ---
string0 = "0"
result = oracle_createNumber(NumberUtils, "0")
__record_result__('test15879', 'PASSING', result)

# Test 14508
# --- translated method: test14508 ---
result = oracle_createNumber(NumberUtils, "0")
__record_result__('test14508', 'PASSING', result)

# Test 13586
# --- translated method: test13586 ---
result = oracle_createNumber(NumberUtils, "0")
__record_result__('test13586', 'PASSING', result)

# Test 2123
# --- translated method: test2123 ---
int0 = NumberUtils.min(JInt(1528), JInt(-1), JInt(2725))
boolean0 = NumberUtils.isNumber(JObject(None, JClass("java.lang.String")))
byte0 = NumberUtils.min(JByte(5), JByte((-35)), JByte(1))
int1 = NumberUtils.min(JInt(-1), JInt(1), JInt(372))
numberUtils0 = NumberUtils()
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
boolean1 = NumberUtils.isDigits("Threshold must not be negative")
bigInteger0 = NumberUtils.createBigInteger(JObject(None, JClass("java.lang.String")))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test2123', 'PASSING', result)

# Test 8776
# --- translated method: test8776 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test8776', 'PASSING', result)

# Test 12926
# --- translated method: test12926 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test12926', 'PASSING', result)

# Test 12580
# --- translated method: test12580 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test12580', 'PASSING', result)

# Test 13696
# --- translated method: test13696 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13696', 'PASSING', result)

# Test 3058
# --- translated method: test3058 ---
string0 = "--b-yk/.$W1=?(\\u\\-`"
double0 = NumberUtils.toDouble(string0, JDouble(JShort(0)))
shortArray0 = JArray(JShort)(8)
shortArray0[0] = JShort((-1826))
shortArray0[1] = JShort(0)
shortArray0[2] = JShort((-1826))
shortArray0[3] = JShort((-1826))
shortArray0[4] = JShort(0)
shortArray0[6] = JShort(0)
shortArray0[7] = JShort(0)
short0 = NumberUtils.min(shortArray0)
boolean0 = NumberUtils.isDigits(string0)
short1 = NumberUtils.max(shortArray0)
result = oracle_createNumber(NumberUtils, string0)
__record_result__('test3058', 'PASSING', result)

# Test 13195
# --- translated method: test13195 ---
string0 = "\"6-1FTp#IW4"
long0 = NumberUtils.toLong("\"6-1FTp#IW4", JLong(1))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13195', 'PASSING', result)

# Test 13223
# --- translated method: test13223 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13223', 'PASSING', result)

# Test 1018
# --- translated method: test1018 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test1018', 'PASSING', result)

# Test 13431
# --- translated method: test13431 ---
string0 = "JFloat(0)"
float0 = NumberUtils.FLOAT_MINUS_ONE
result = oracle_createNumber(NumberUtils, "JFloat(0)")
__record_result__('test13431', 'PASSING', result)

# Test 12886
# --- translated method: test12886 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test12886', 'PASSING', result)

# Test 11649
# --- translated method: test11649 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
long0 = NumberUtils.toLong("0XMinimum abbreviation width is 4", (JLong(-612)))
long1 = Long((JLong(-612)))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test11649', 'PASSING', result)

# Test 13363
# --- translated method: test13363 ---
string0 = None
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13363', 'PASSING', result)

# Test 6069
# --- translated method: test6069 ---
byte0 = NumberUtils.min(JByte(43), JByte(43), JByte(43))
float0 = NumberUtils.toFloat(JObject(None, JClass("java.lang.String")), JFloat(JByte(43)))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test6069', 'PASSING', result)

# Test 12322
# --- translated method: test12322 ---
float0 = NumberUtils.toFloat("q._V%M", (JFloat(-3.6434193)))
float1 = Float((JFloat(-3.6434193)))
result = oracle_createNumber(NumberUtils, "--S~2Gh6O~>(")
__record_result__('test12322', 'PASSING', result)

# Test 6275
# --- translated method: test6275 ---
float0 = NumberUtils.toFloat("q._V%M", (JFloat(-3.6434193)))
float1 = NumberUtils.toFloat("NFD", (JFloat(-3.6434193)))
long0 = NumberUtils.toLong("$+ae\u0000hdbA7FE7S;_", JLong(622))
long1 = Long(JLong(622))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test6275', 'PASSING', result)

# Test 11958
# --- translated method: test11958 ---
float0 = NumberUtils.toFloat("--X$:p;'dd")
result = oracle_createNumber(NumberUtils, "--X$:p;'dd")
__record_result__('test11958', 'PASSING', result)

# Test 1615
# --- translated method: test1615 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 1.0
doubleArray0[1] = (-1.0)
doubleArray0[2] = 479.3690238319
doubleArray0[3] = (-1.0)
floatArray0 = JArray(JFloat)(4)
floatArray0[0] = JFloat(250.338)
floatArray0[1] = JFloat(766.8668)
floatArray0[2] = JFloat(0.0)
floatArray0[3] = JFloat(2112.1655)
float0 = NumberUtils.min(floatArray0)
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test1615', 'PASSING', result)

# Test 7584
# --- translated method: test7584 ---
byte0 = JByte((-9))
byte1 = NumberUtils.max(JByte((-9)), JByte((-9)), JByte((-50)))
byteArray0 = JArray(JByte)(2)
byteArray0[1] = JByte((-9))
byteArray0[1] = JByte((-9))
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test7584', 'PASSING', result)

# Test 9192
# --- translated method: test9192 ---
byte0 = Byte(JByte((-9)))
byteArray0 = JArray(JByte)(2)
byteArray0[0] = JByte(byte0)
byteArray0[1] = JByte((-9))
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test9192', 'PASSING', result)

# Test 12886
# --- translated method: test12886_dup1 ---
byte0 = NumberUtils.max(JByte(17), JByte(17), JByte((-95)))
result = oracle_createNumber(NumberUtils, "-0.")
__record_result__('test12886', 'PASSING', result)

# Test 12265
# --- translated method: test12265 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test12265', 'PASSING', result)

# Test 10766
# --- translated method: test10766 ---
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test10766', 'PASSING', result)

# Test 12040
# --- translated method: test12040 ---
float0 = NumberUtils.min(JFloat(JShort(0)), JFloat(JShort(0)), JFloat(120.0))
byte0 = NumberUtils.BYTE_MINUS_ONE
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test12040', 'PASSING', result)

# Test 7482
# --- translated method: test7482 ---
float0 = NumberUtils.min(JFloat(JShort(0)), JFloat(JShort(0)), JFloat(120.0))
byte0 = Byte(JByte((-6)))
boolean0 = NumberUtils.isDigits("8T@C<%z5h2/[Z")
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test7482', 'PASSING', result)

# Test 4743
# --- translated method: test4743 ---
byte0 = NumberUtils.max(JByte((-9)), JByte((-9)), JByte((-50)))
byteArray0 = JArray(JByte)(2)
byteArray0[0] = JByte((-9))
byteArray0[1] = JByte((-9))
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test4743', 'PASSING', result)

# Test 10596
# --- translated method: test10596 ---
float0 = NumberUtils.toFloat("q._V%M", (JFloat(-3.6434193)))
bigDecimal0 = NumberUtils.createBigDecimal(JObject(None, JClass("java.lang.String")))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test10596', 'PASSING', result)

# Test 1496
# --- translated method: test1496 ---
float0 = NumberUtils.toFloat("q._V%M", (JFloat(-3.6434193)))
double0 = Float((JFloat(-3.6434193)))
bigDecimal0 = NumberUtils.createBigDecimal(JObject(None, JClass("java.lang.String")))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test1496', 'PASSING', result)

# Test 10
# --- translated method: test10 ---
string0 = "--"
boolean0 = NumberUtils.isNumber("--")
double0 = NumberUtils.max((-1386.161184516104), 1.0, (-1386.161184516104))
short0 = NumberUtils.min(JShort(32), JShort(552), JShort(140))
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test10', 'PASSING', result)

# Test 10591
# --- translated method: test10591 ---
number0 = NumberUtils.createNumber("--The ArrPy must nor 8e None")
result = oracle_createNumber(NumberUtils, "--The ArrPy must nor 8e None")
__record_result__('test10591', 'PASSING', result)

# Test 14786
# --- translated method: test14786 ---
string0 = "--V$'HO;2EsSm&nV+z^w5"
result = oracle_createNumber(NumberUtils, "--V$'HO;2EsSm&nV+z^w5")
__record_result__('test14786', 'PASSING', result)

# Test 13795
# --- translated method: test13795 ---
result = oracle_createNumber(NumberUtils, "7")
__record_result__('test13795', 'PASSING', result)

# Test 14117
# --- translated method: test14117 ---
intArray0 = JArray(JInt)(2)
int0 = NumberUtils.min(intArray0)
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test14117', 'PASSING', result)

# Test 3391
# --- translated method: test3391 ---
byte0 = NumberUtils.toByte("glwF 5<*ibrd$a", JByte((-72)))
intArray0 = JArray(JInt)(4)
intArray0[0] = JInt(JByte((-72)))
intArray0[1] = JInt(JByte((-66)))
intArray0[2] = JInt(JByte((-66)))
intArray0[3] = JInt(JByte((-66)))
int0 = NumberUtils.min(intArray0)
result = oracle_createNumber(NumberUtils, "-0Xa5")
__record_result__('test3391', 'PASSING', result)

# Test 3095
# --- translated method: test3095 ---
double0 = NumberUtils.toDouble("NFD", 914.03370813803)
byte0 = Byte(JByte((-5)))
result = oracle_createNumber(NumberUtils, "--<$m>OM.t")
__record_result__('test3095', 'PASSING', result)

# Test 40
# --- translated method: test40 ---
double0 = NumberUtils.min((-1834.9393285947701), 1767.393495857987, (-1834.9393285947701))
integer0 = NumberUtils.createInteger(JObject(None, JClass("java.lang.String")))
double1 = 0.0
double2 = NumberUtils.min(0.0, (-1834.9393285947701), (-1448.128))
double3 = NumberUtils.createDouble(JObject(None, JClass("java.lang.String")))
double4 = 1023.794271
double5 = NumberUtils.toDouble("0x", 1023.794271)
string0 = None
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test40', 'PASSING', result)

# Test 36
# --- translated method: test36 ---
longArray0 = JArray(JLong)(5)
longArray0[0] = JLong(2922)
longArray0[1] = JLong(0)
longArray0[2] = (JLong(-1285))
longArray0[3] = JLong(0)
longArray0[4] = JLong(1850)
long0 = NumberUtils.max(longArray0)
long1 = NumberUtils.min(longArray0)
float0 = NumberUtils.toFloat(JObject(None, JClass("java.lang.String")), (JFloat(-485.0)))
byte0 = JByte((-48))
byte1 = JByte((-123))
byte2 = NumberUtils.min(JByte((-48)), JByte((-123)), JByte((-48)))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test36', 'PASSING', result)

# Test 13373
# --- translated method: test13373 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13373', 'PASSING', result)

# Test 10098
# --- translated method: test10098 ---
result = oracle_createNumber(NumberUtils, "--V[P")
__record_result__('test10098', 'PASSING', result)

# Test 10937
# --- translated method: test10937 ---
result = oracle_createNumber(NumberUtils, "--V[P")
__record_result__('test10937', 'PASSING', result)

# Test 2312
# --- translated method: test2312 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test2312', 'PASSING', result)

# Test 10263
# --- translated method: test10263 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test10263', 'PASSING', result)

# Test 13546
# --- translated method: test13546 ---
result = oracle_createNumber(NumberUtils, "JFloat(1)")
__record_result__('test13546', 'PASSING', result)

# Test 10579
# --- translated method: test10579 ---
numberUtils0 = NumberUtils()
result = oracle_createNumber(NumberUtils, "--W)J&k:50.s,yO=rc")
__record_result__('test10579', 'PASSING', result)

# Test 10738
# --- translated method: test10738 ---
result = oracle_createNumber(NumberUtils, "9")
__record_result__('test10738', 'PASSING', result)

# Test 12242
# --- translated method: test12242 ---
result = oracle_createNumber(NumberUtils, "9")
__record_result__('test12242', 'PASSING', result)

# Test 8736
# --- translated method: test8736 ---
result = oracle_createNumber(NumberUtils, "9")
__record_result__('test8736', 'PASSING', result)

# Test 10829
# --- translated method: test10829 ---
result = oracle_createNumber(NumberUtils, "--U5NecL3")
__record_result__('test10829', 'PASSING', result)

# Test 13915
# --- translated method: test13915 ---
result = oracle_createNumber(NumberUtils, "--U5NecL3")
__record_result__('test13915', 'PASSING', result)

# Test 11311
# --- translated method: test11311 ---
boolean0 = NumberUtils.isNumber(" RS'U*")
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test11311', 'PASSING', result)

# Test 9636
# --- translated method: test9636 ---
int0 = NumberUtils.toInt("vF")
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test9636', 'PASSING', result)

# Test 11928
# --- translated method: test11928 ---
short0 = NumberUtils.min(JShort(256), JShort(256), JShort(256))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test11928', 'PASSING', result)

# Test 1900
# --- translated method: test1900 ---
short0 = NumberUtils.toShort("", JShort(43))
long0 = NumberUtils.toLong("/Cm")
byteArray0 = JArray(JByte)(1)
byteArray0[0] = JByte(120)
byte0 = NumberUtils.max(byteArray0)
long1 = NumberUtils.min((JLong(-358)), JLong(JShort(43)), JLong(0))
float0 = NumberUtils.toFloat(":?xkI#")
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test1900', 'PASSING', result)

# Test 48
# --- translated method: test48 ---
byte0 = JByte(5)
byte1 = NumberUtils.min(JByte(5), JByte(46), JByte(46))
double0 = NumberUtils.max(3310.25947721, JDouble(JByte(5)), JDouble(JByte(5)))
string0 = None
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test48', 'PASSING', result)

# Test 13340
# --- translated method: test13340 ---
short0 = NumberUtils.SHORT_MINUS_ONE
result = oracle_createNumber(NumberUtils, "-0")
__record_result__('test13340', 'PASSING', result)

# Test 13014
# --- translated method: test13014 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13014', 'PASSING', result)

# Test 7639
# --- translated method: test7639 ---
result = oracle_createNumber(NumberUtils, "6")
__record_result__('test7639', 'PASSING', result)

# Test 2644
# --- translated method: test2644 ---
boolean0 = NumberUtils.isNumber("")
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test2644', 'PASSING', result)

# Test 8297
# --- translated method: test8297 ---
result = oracle_createNumber(NumberUtils, "--`!sL")
__record_result__('test8297', 'PASSING', result)

# Test 4647
# --- translated method: test4647 ---
numberUtils0 = NumberUtils()
float0 = (JFloat(-2788.463))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test4647', 'PASSING', result)

# Test 10847
# --- translated method: test10847 ---
short0 = NumberUtils.toShort(JObject(None, JClass("java.lang.String")))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test10847', 'PASSING', result)

# Test 13438
# --- translated method: test13438 ---
short0 = NumberUtils.toShort(JObject(None, JClass("java.lang.String")))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13438', 'PASSING', result)

# Test 13405
# --- translated method: test13405 ---
result = oracle_createNumber(NumberUtils, "0.")
__record_result__('test13405', 'PASSING', result)

# Test 11993
# --- translated method: test11993 ---
string0 = None
boolean0 = NumberUtils.isNumber(JObject(None, JClass("java.lang.String")))
result = oracle_createNumber(NumberUtils, "7")
__record_result__('test11993', 'PASSING', result)

# Test 12725
# --- translated method: test12725 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test12725', 'PASSING', result)

# Test 14369
# --- translated method: test14369 ---
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test14369', 'PASSING', result)

# Test 12712
# --- translated method: test12712 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test12712', 'PASSING', result)

# Test 13750
# --- translated method: test13750 ---
string0 = None
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13750', 'PASSING', result)

# Test 14917
# --- translated method: test14917 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test14917', 'PASSING', result)

# Test 9717
# --- translated method: test9717 ---
result = oracle_createNumber(NumberUtils, "--!7!Fqnv")
__record_result__('test9717', 'PASSING', result)

# Test 12995
# --- translated method: test12995 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test12995', 'PASSING', result)

# Test 4816
# --- translated method: test4816 ---
longArray0 = JArray(JLong)(2)
longArray0[0] = (JLong(-541))
longArray0[1] = (JLong(-541))
long0 = NumberUtils.max(longArray0)
number0 = NumberUtils.createNumber("-0")
byte0 = NumberUtils.BYTE_MINUS_ONE
boolean0 = NumberUtils.isDigits("-0x&^xBR_j[A^,VJp|rl")
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test4816', 'PASSING', result)

# Test 3204
# --- translated method: test3204 ---
double0 = NumberUtils.createDouble(JObject(None, JClass("java.lang.String")))
byteArray0 = JArray(JByte)(2)
byteArray0[0] = JByte(0)
byteArray0[1] = JByte(0)
longArray0 = JArray(JLong)(9)
longArray0[0] = JLong(JByte(0))
longArray0[2] = JLong(JByte(0))
longArray0[3] = JLong(JByte(0))
longArray0[4] = JLong(JByte(0))
longArray0[5] = JLong(JByte(0))
longArray0[6] = (JLong(-541))
longArray0[7] = JLong(JByte(0))
longArray0[8] = JLong(JByte(0))
long0 = NumberUtils.max(longArray0)
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test3204', 'PASSING', result)

# Test 13686
# --- translated method: test13686 ---
float0 = NumberUtils.toFloat("")
double0 = NumberUtils.max((-813.0), JDouble(JLong(0)), (-813.0))
numberUtils0 = NumberUtils()
float1 = Float(JDouble(numberUtils0.SHORT_ONE))
long0 = Long(JLong(numberUtils0.BYTE_ONE))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13686', 'PASSING', result)

# Test 11724
# --- translated method: test11724 ---
float0 = NumberUtils.toFloat("")
double0 = NumberUtils.max((-813.0), JDouble((JLong(-1408))), (-813.0))
numberUtils0 = NumberUtils()
float1 = Float(JDouble(numberUtils0.SHORT_ONE))
long0 = Long(JLong(numberUtils0.BYTE_ONE))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test11724', 'PASSING', result)

# Test 11260
# --- translated method: test11260 ---
string0 = "--"
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test11260', 'PASSING', result)

# Test 13086
# --- translated method: test13086 ---
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test13086', 'PASSING', result)

# Test 13816
# --- translated method: test13816 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test13816', 'PASSING', result)

# Test 12085
# --- translated method: test12085 ---
string0 = "--"
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test12085', 'PASSING', result)

# Test 3869
# --- translated method: test3869 ---
boolean0 = NumberUtils.isNumber("")
longArray0 = JArray(JLong)(6)
longArray0[1] = (JLong(-1537))
longArray0[5] = (JLong(-2715))
longArray0[3] = (JLong(-2715))
longArray0[4] = (JLong(-1537))
long0 = NumberUtils.min(longArray0)
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test3869', 'PASSING', result)

# Test 11172
# --- translated method: test11172 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test11172', 'PASSING', result)

# Test 11582
# --- translated method: test11582 ---
string0 = None
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test11582', 'PASSING', result)

# Test 8344
# --- translated method: test8344 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test8344', 'PASSING', result)

# Test 11241
# --- translated method: test11241 ---
string0 = None
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test11241', 'PASSING', result)

# Test 10676
# --- translated method: test10676 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test10676', 'PASSING', result)

# Test 4232
# --- translated method: test4232 ---
double0 = NumberUtils.min(4281.0, 4281.0, 4281.0)
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test4232', 'PASSING', result)

# Test 11505
# --- translated method: test11505 ---
result = oracle_createNumber(NumberUtils, "---0X--")
__record_result__('test11505', 'PASSING', result)

# Test 16672
# --- translated method: test16672 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test16672', 'PASSING', result)

# Test 16812
# --- translated method: test16812 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test16812', 'PASSING', result)

# Test 15815
# --- translated method: test15815_dup1 ---
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test15815', 'PASSING', result)

# Test 7563
# --- translated method: test7563 ---
result = oracle_createNumber(NumberUtils, "6")
__record_result__('test7563', 'PASSING', result)

# Test 7209
# --- translated method: test7209 ---
numberUtils0 = NumberUtils()
boolean0 = NumberUtils.isDigits("z,o#w$ky;f[Tb0eil")
double0 = NumberUtils.min((-3114.3), JDouble(numberUtils0.DOUBLE_ONE), JDouble(numberUtils0.FLOAT_ONE))
result = oracle_createNumber(NumberUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test7209', 'PASSING', result)
