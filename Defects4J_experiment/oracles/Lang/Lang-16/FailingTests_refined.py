import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-16b-bundle"
JVM11  = r"Java\jdk-11\bin\server\jvm.dll"  # ensure Java 11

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

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')
# Test 15858
# --- translated method: test15858 ---
# Declared exception: java.lang.NumberFormatException
# MsJ7UnCiHF8\":.EnR is not a valid number.
result = oracle_createNumber(NumberUtils, "MsJ7UnCiHF8\":.EnR")
__record_result__('test15858', 'FAILING', result)


# Test 15744
# --- translated method: test15744 ---
# Declared exception: java.lang.NumberFormatException
# -0KXNFD is not a valid number.
result = oracle_createNumber(NumberUtils, "-0KXNFD")
__record_result__('test15744', 'FAILING', result)


# Test 15707
# --- translated method: test15707 ---
# Declared exception: java.lang.NumberFormatException
# /?,K\u0007I`hKeG is not a valid number.
result = oracle_createNumber(NumberUtils, "/?,K\u0007I`hKeG")
__record_result__('test15707', 'FAILING', result)


# Test 15334
# --- translated method: test15334 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "-0X\"scObf_@reJz;GQy))0")
__record_result__('test15334', 'FAILING', result)


# Test 15706
# --- translated method: test15706 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "0X.")
__record_result__('test15706', 'FAILING', result)


# Test 14544
# --- translated method: test14544 ---
# Declared exception: java.lang.NumberFormatException
# sun.text.Normalizer is not available is not a valid number.
result = oracle_createNumber(NumberUtils, "sun.text.Normalizer is not available")
__record_result__('test14544', 'FAILING', result)


# Test 15404
# --- translated method: test15404 ---
# Declared exception: java.lang.NumberFormatException
# -0XThreshold must not be negative is not a valid number.
result = oracle_createNumber(NumberUtils, "-0XThreshold must not be negative")
__record_result__('test15404', 'FAILING', result)


# Test 15053
# --- translated method: test15053 ---
# Declared exception: java.lang.NumberFormatException
# #0U|D?_%.y>-J*'$ is not a valid number.
result = oracle_createNumber(NumberUtils, "#0U|D?_%.y>-J*'$")
__record_result__('test15053', 'FAILING', result)


# Test 13489
# --- translated method: test13489 ---
# Declared exception: java.lang.NumberFormatException
# .*~%on)4e is not a valid number.
result = oracle_createNumber(NumberUtils, ".*~%on)4e")
__record_result__('test13489', 'FAILING', result)


# Test 15293
# --- translated method: test15293 ---
# Declared exception: java.lang.NumberFormatException
# hRd4.F0v<&H;]3YF is not a valid number.
result = oracle_createNumber(NumberUtils, "hRd4.F0v<&H;]3YF")
__record_result__('test15293', 'FAILING', result)


# Test 13704
# --- translated method: test13704 ---
float0 = NumberUtils.toFloat("^J")
string0 = "0X^Jz:/\"uj JFloat(0),F"
# Declared exception: java.lang.NumberFormatException
# 0X^Jz:/\"uj 0f,F is not a valid number.
result = oracle_createNumber(NumberUtils, "0X^Jz:/\"uj JFloat(0),F")
__record_result__('test13704', 'FAILING', result)


# Test 12260
# --- translated method: test12260 ---
float0 = NumberUtils.FLOAT_ZERO
float1 = NumberUtils.FLOAT_MINUS_ONE
float2 = NumberUtils.toFloat(".FbcKo9bj3.upbHT")
# Declared exception: java.lang.NumberFormatException
# CEDN is not a valid number.
result = oracle_createNumber(NumberUtils, "CEDN")
__record_result__('test12260', 'FAILING', result)


# Test 13626
# --- translated method: test13626 ---
# Declared exception: java.lang.NumberFormatException
# ?y3l is not a valid number.
result = oracle_createNumber(NumberUtils, "?y3l")
__record_result__('test13626', 'FAILING', result)


# Test 13588
# --- translated method: test13588 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "0d.")
__record_result__('test13588', 'FAILING', result)


# Test 15641
# --- translated method: test15641 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "d.")
__record_result__('test15641', 'FAILING', result)


# Test 12843
# --- translated method: test12843 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "-0X\"scObf_@reez;GQy))0")
__record_result__('test12843', 'FAILING', result)


# Test 14821
# --- translated method: test14821 ---
# Declared exception: java.lang.NumberFormatException
# E*i) is not a valid number.
result = oracle_createNumber(NumberUtils, "E*i)")
__record_result__('test14821', 'FAILING', result)


# Test 15874
# --- translated method: test15874 ---
# Declared exception: java.lang.NumberFormatException
# mt6AGr( is not a valid number.
result = oracle_createNumber(NumberUtils, "mt6AGr(")
__record_result__('test15874', 'FAILING', result)


# Test 13153
# --- translated method: test13153 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
int0 = NumberUtils.min(JInt(1896), JInt(1739), JInt(2139))
long0 = NumberUtils.createLong(JObject(None, JClass("java.lang.String")))
long1 = NumberUtils.max(JLong(2139), JLong(1896), JLong(1739))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbreviation width with offset is 7")
__record_result__('test13153', 'FAILING', result)


# Test 13916
# --- translated method: test13916 ---
# Declared exception: java.lang.NumberFormatException
# SecurityException occurred is not a valid number.
result = oracle_createNumber(NumberUtils, "SecurityException occurred")
__record_result__('test13916', 'FAILING', result)


# Test 15914
# --- translated method: test15914 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "-0X\"scOxf_@reJz;GQy))0")
__record_result__('test15914', 'FAILING', result)


# Test 15682
# --- translated method: test15682 ---
string0 = "+-0XNFD"
# Declared exception: java.lang.NumberFormatException
# +-0XNFD is not a valid number.
result = oracle_createNumber(NumberUtils, "+-0XNFD")
__record_result__('test15682', 'FAILING', result)


# Test 15815
# --- translated method: test15815 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "2Jrg4`[d'96Sk2-e0")
__record_result__('test15815', 'FAILING', result)


# Test 14387
# --- translated method: test14387 ---
# Declared exception: java.lang.NumberFormatException
# -0XNFD is not a valid number.
result = oracle_createNumber(NumberUtils, "-0XNFD")
__record_result__('test14387', 'FAILING', result)


# Test 9115
# --- translated method: test9115 ---
short0 = Short(JShort((-33)))
# Declared exception: java.lang.NumberFormatException
# 3=ul is not a valid number.
result = oracle_createNumber(NumberUtils, "3=ul")
__record_result__('test9115', 'FAILING', result)


# Test 11173
# --- translated method: test11173 ---
# Declared exception: java.lang.NumberFormatException
# normal`ze is not a valid number.
result = oracle_createNumber(NumberUtils, "normal`ze")
__record_result__('test11173', 'FAILING', result)


# Test 14557
# --- translated method: test14557 ---
# Declared exception: java.lang.NumberFormatException
# )tw=$'F!0e!JTo is not a valid number.
result = oracle_createNumber(NumberUtils, ")tw=$'F!0e!JTo")
__record_result__('test14557', 'FAILING', result)


# Test 9901
# --- translated method: test9901 ---
float0 = NumberUtils.FLOAT_ZERO
float1 = NumberUtils.FLOAT_ONE
double0 = NumberUtils.toDouble("-0XStrings mus not be None", (-4221.499145))
short0 = Short(JShort((-1)))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "...")
__record_result__('test9901', 'FAILING', result)


# Test 4606
# --- translated method: test4606 ---
byte0 = NumberUtils.toByte("NFD", JByte(34))
float0 = NumberUtils.toFloat("--taUy5CiHDZ$")
# Declared exception: java.lang.NumberFormatException
# NFD is not a valid number.
result = oracle_createNumber(NumberUtils, "NFD")
__record_result__('test4606', 'FAILING', result)


# Test 3841
# --- translated method: test3841 ---
int0 = NumberUtils.toInt(" is not a valid number.", 65)
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
byte0 = JByte(108)
byteArray0 = JArray(JDouble)(4)
byteArray0[0] = JByte(108)
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbreviation width with offset is 7")
__record_result__('test3841', 'FAILING', result)


# Test 3631
# --- translated method: test3631 ---
string0 = "6-Xl"
# Declared exception: java.lang.NumberFormatException
# 6-Xl is not a valid number.
result = oracle_createNumber(NumberUtils, "6-Xl")
__record_result__('test3631', 'FAILING', result)


# Test 3114
# --- translated method: test3114 ---
byte0 = NumberUtils.toByte("p{InCombiningDiacriticalMarks}+", JByte(1))
byte1 = NumberUtils.toByte("u]", JByte(1))
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = JDouble(JByte(2))
doubleArray0[1] = JDouble(JByte(1))
double0 = NumberUtils.min(doubleArray0)
float0 = NumberUtils.max(JFloat(1.0), (JFloat(-1.9659724)), Float.NaN)
float1 = NumberUtils.toFloat("u]")
int0 = NumberUtils.toInt("The stripAccentsJObject(method requires at least Java 1.6 or a Sun JVM")
int1 = NumberUtils.toInt(JObject(None, JClass("java.lang.String")), 70)
int2 = NumberUtils.toInt("(txv")
# Declared exception: java.lang.NumberFormatException
# For input string: \"-normalize\"
result = oracle_createNumber(NumberUtils, "-0xnormalize")
__record_result__('test3114', 'FAILING', result)


# Test 2706
# --- translated method: test2706 ---
# Declared exception: java.lang.NumberFormatException
# -0X is not a valid number.
result = oracle_createNumber(NumberUtils, "-0X")
__record_result__('test2706', 'FAILING', result)


# Test 8671
# --- translated method: test8671 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"y3\"
result = oracle_createNumber(NumberUtils, "y3")
__record_result__('test8671', 'FAILING', result)


# Test 1476
# --- translated method: test1476 ---
byte0 = NumberUtils.toByte("java.text.Normalizer is not available", JByte(100))
byte1 = NumberUtils.min(JByte(46), JByte(46), JByte(100))
doubleArray0 = JArray(JDouble)(1)
double0 = NumberUtils.min(doubleArray0)
float0 = NumberUtils.max(JFloat(2840.0), JFloat(0.0), (JFloat(-1.0)))
float1 = NumberUtils.toFloat("u]")
int0 = NumberUtils.toInt("java.text.Normalizer is not available")
int1 = NumberUtils.toInt("u]", (-916))
int2 = NumberUtils.toInt("-0xnormalize")
# Declared exception: java.lang.NumberFormatException
# 0-(0<(N[4.>mhSnqr~ is not a valid number.
result = oracle_createNumber(NumberUtils, "0-(0<(N[4.>mhSnqr~")
__record_result__('test1476', 'FAILING', result)


# Test 1340
# --- translated method: test1340 ---
string0 = ""
boolean0 = NumberUtils.isDigits("")
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = (-1930.25617)
doubleArray0[1] = (-113.0)
doubleArray0[2] = (-1836.9405)
doubleArray0[3] = (-3005.4255)
double0 = NumberUtils.min(doubleArray0)
string1 = "L-eNa6A5$==acp"
# Declared exception: java.lang.NumberFormatException
# 0X is not a valid number. is not a valid number.
result = oracle_createNumber(NumberUtils, "0X is not a valid number.")
__record_result__('test1340', 'FAILING', result)


# Test 7406
# --- translated method: test7406 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-s+\"
result = oracle_createNumber(NumberUtils, "-0xs+")
__record_result__('test7406', 'FAILING', result)


# Test 866
# --- translated method: test866 ---
long0 = NumberUtils.min((JLong(-472)), JLong(5931), (JLong(-12)))
# Declared exception: java.lang.NumberFormatException
# normalize is not a valid number.
result = oracle_createNumber(NumberUtils, "normalize")
__record_result__('test866', 'FAILING', result)


# Test 678
# --- translated method: test678 ---
boolean0 = NumberUtils.isDigits("")
byte0 = NumberUtils.toByte("H,?c{#4U9+*!~X|,AW")
intArray0 = JArray(JInt)(3)
intArray0[0] = JInt(JByte(0))
intArray0[1] = (-867)
intArray0[2] = JInt(JByte(0))
int0 = NumberUtils.max(intArray0)
long0 = NumberUtils.max(JLong(0), JLong(0), JLong(1947))
long1 = NumberUtils.min(JLong(0), JLong(1), (JLong(-1)))
double0 = NumberUtils.toDouble("")
floatArray0 = JArray(JFloat)(2)
floatArray0[0] = JFloat(JLong(1))
floatArray0[1] = JFloat(0)
float0 = NumberUtils.max(floatArray0)
longArray0 = JArray(JLong)(4)
longArray0[0] = (JLong(-1))
longArray0[1] = JLong(0)
longArray0[3] = JLong(1947)
long2 = NumberUtils.max(longArray0)
# Declared exception: java.lang.NumberFormatException
# ^Jz:/\"uj 0f,F is not a valid number.
result = oracle_createNumber(NumberUtils, "^Jz:/\"uj JFloat(0),F")
__record_result__('test678', 'FAILING', result)

# Test 548
# --- translated method: test548 ---
int0 = 65
int1 = NumberUtils.toInt(") Im][Yw", 65)
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
int2 = NumberUtils.min(65, 65, 2)
long0 = NumberUtils.max((JLong(-897)), (JLong(-897)), JLong(65))
byte0 = JByte(108)
byteArray0 = JArray(JByte)(8)
byteArray0[0] = JByte(108)
byteArray0[1] = JByte(108)
byteArray0[2] = JByte(108)
byteArray0[3] = JByte(108)
byteArray0[4] = JByte(108)
byteArray0[5] = JByte(108)
byteArray0[6] = JByte(108)
byteArray0[7] = JByte(108)
byte1 = NumberUtils.min(byteArray0)
int3 = NumberUtils.toInt(JObject(None, JClass("java.lang.String")), JInt(JByte(108)))
string1 = "sun.text.Normalizer is not available"
# Declared exception: java.lang.NumberFormatException
# sun.text.Normalizer is not available is not a valid number.
result = oracle_createNumber(NumberUtils, "sun.text.Normalizer is not available")
result = oracle_createNumber(NumberUtils, "^Jz:/\"uj JFloat(0),F")
__record_result__('test548', 'FAILING', result)

# Test 461
# --- translated method: test461 ---
float0 = NumberUtils.toFloat("kP*1")
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
result = oracle_createNumber(NumberUtils, "")
__record_result__('test461', 'FAILING', result)


# Test 379
# --- translated method: test379 ---
string0 = "taUy5CiHDZ$"
float0 = (JFloat(-1510.6239))
float1 = NumberUtils.toFloat("taUy5CiHDZ$", (JFloat(-1510.6239)))
double0 = NumberUtils.toDouble("taUy5CiHDZ$")
boolean0 = NumberUtils.isDigits("taUy5CiHDZ$")
doubleArray0 = JArray(JDouble)(8)
byte0 = NumberUtils.toByte("#%1-^j)-1S<", JByte(115))
double1 = NumberUtils.min(doubleArray0)
# Declared exception: java.lang.NumberFormatException
# -;T~XhF is not a valid number.
result = oracle_createNumber(NumberUtils, "-;T~XhF")
__record_result__('test379', 'FAILING', result)



# Test 76
# --- translated method: test76 ---
string0 = "Minimum abbreviation width is 4"
byte0 = JByte(0)
byte1 = NumberUtils.toByte("Minimum abbreviation width is 4", JByte(0))
double0 = NumberUtils.max(555.0, JDouble(JByte(0)), JDouble(JByte(0)))
intArray0 = JArray(JInt)(5)
intArray0[0] = JInt(JByte(0))
intArray0[1] = JInt(JByte(0))
intArray0[2] = JInt(JByte(0))
intArray0[3] = JInt(JByte(0))
intArray0[4] = JInt(JByte(0))
int0 = NumberUtils.max(intArray0)
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbreviation width is 4")
__record_result__('test76', 'FAILING', result)

# Test 8628
# --- translated method: test8628 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbreviation width is 4")
__record_result__('test8628', 'FAILING', result)

# Test 54
# --- translated method: test54 ---
string0 = "^Jz:/\"uj JFloat(0),F"
long0 = NumberUtils.toLong("^Jz:/\"uj JFloat(0),F")
double0 = NumberUtils.min(JDouble(JLong(0)), JDouble(JLong(0)), 1.0)
long1 = JLong(438)
long2 = NumberUtils.max(JLong(438), JLong(438), JLong(438))
short0 = NumberUtils.min(JShort(527), JShort(527), JShort(2375))
float0 = NumberUtils.max(JFloat(JLong(438)), JFloat(JShort(527)), JFloat(JShort(527)))
boolean0 = NumberUtils.isNumber("")
numberUtils0 = NumberUtils()
# Declared exception: java.lang.NumberFormatException
# ^Jz:/\"uj 0f,F is not a valid number.
result = oracle_createNumber(NumberUtils, "^Jz:/\"uj JFloat(0),F")
__record_result__('test54', 'FAILING', result)

# Test 11732
# --- translated method: test11732 ---
# Declared exception: java.lang.NumberFormatException
# <-^Jz:/\"uj 0f,F is not a valid number.
result = oracle_createNumber(NumberUtils, "<-^Jz:/\"uj JFloat(0),F")
__record_result__('test11732', 'FAILING', result)


# Test 38
# --- translated method: test38 ---
int0 = 101
int1 = 0
int2 = 571
int3 = NumberUtils.max(JByte(101), JByte(0), JByte(571))
float0 = NumberUtils.createFloat(JObject(None, JClass("java.lang.String")))
# Declared exception: java.lang.NumberFormatException
# Strings must not be null is not a valid number.
result = oracle_createNumber(NumberUtils, "Strings must not be None")
__record_result__('test38', 'FAILING', result)

# Test 24
# --- translated method: test24 ---
float0 = NumberUtils.toFloat(" is not a valid number.")
# Declared exception: java.lang.NumberFormatException
# is not a valid number. is not a valid number.
result = oracle_createNumber(NumberUtils, " is not a valid number.")
__record_result__('test24', 'FAILING', result)


# Test 22
# --- translated method: test22 ---
byte0 = JByte((-113))
byte1 = NumberUtils.max(JByte((-1)), JByte((-113)), JByte((-113)))
# Declared exception: java.lang.NumberFormatException
# vX-M is not a valid number.
result = oracle_createNumber(NumberUtils, "vX-M")
__record_result__('test22', 'FAILING', result)

# Test 16
# --- translated method: test16 ---
boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^")
boolean1 = NumberUtils.isNumber("!8wSV=(GLMW^")
# Undeclared exception: java.lang.NumberFormatException
# For input string: \"The Array must not be null\"
result = oracle_createNumber(NumberUtils, "The Array must not be None")
__record_result__('test16', 'FAILING', result)

# Test 2
# --- translated method: test2 ---
string0 = ""
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
result = oracle_createNumber(NumberUtils, "")
__record_result__('test2', 'FAILING', result)


# Test 3523
# --- translated method: test3523 ---
# Declared exception: java.lang.NumberFormatException
# vs  is not a valid number.
result = oracle_createNumber(NumberUtils, " vs ")
__record_result__('test3523', 'FAILING', result)


# Test 461
# --- translated method: test461 ---
float0 = NumberUtils.toFloat("kP*1")
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
result = oracle_createNumber(NumberUtils, "")
__record_result__('test461', 'FAILING', result)


# Test 379
# --- translated method: test379 ---
string0 = "taUy5CiHDZ$"
float0 = (JFloat(-1510.6239))
float1 = NumberUtils.toFloat("taUy5CiHDZ$", (JFloat(-1510.6239)))
double0 = NumberUtils.toDouble("taUy5CiHDZ$")
boolean0 = NumberUtils.isDigits("taUy5CiHDZ$")
doubleArray0 = JArray(JDouble)(8)
byte0 = NumberUtils.toByte("#%1-^j)-1S<", JByte(115))
double1 = NumberUtils.min(doubleArray0)
# Declared exception: java.lang.NumberFormatException
# -;T~XhF is not a valid number.
result = oracle_createNumber(NumberUtils, "-;T~XhF")
__record_result__('test379', 'FAILING', result)


# Test 11732
# --- translated method: test11732 ---
# Declared exception: java.lang.NumberFormatException
# <-^Jz:/\"uj 0f,F is not a valid number.
result = oracle_createNumber(NumberUtils, "<-^Jz:/\"uj JFloat(0),F")
__record_result__('test11732', 'FAILING', result)


# Test 24
# --- translated method: test24 ---
float0 = NumberUtils.toFloat(" is not a valid number.")
# Declared exception: java.lang.NumberFormatException
# is not a valid number. is not a valid number.
result = oracle_createNumber(NumberUtils, " is not a valid number.")
__record_result__('test24', 'FAILING', result)


# Test 2
# --- translated method: test2 ---
string0 = ""
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
result = oracle_createNumber(NumberUtils, "")
__record_result__('test2', 'FAILING', result)


# Test 3523
# --- translated method: test3523 ---
# Declared exception: java.lang.NumberFormatException
# vs  is not a valid number.
result = oracle_createNumber(NumberUtils, " vs ")
__record_result__('test3523', 'FAILING', result)


# Test 15753
# --- translated method: test15753 ---
# Declared exception: java.lang.NumberFormatException
# The Array must not be null is not a valid number.
result = oracle_createNumber(NumberUtils, "The Array must not be None")
__record_result__('test15753', 'FAILING', result)


# Test 15467
# --- translated method: test15467 ---
number0 = NumberUtils.createNumber("0")
# Declared exception: java.lang.NumberFormatException
# -0XENt$ is not a valid number.
result = oracle_createNumber(NumberUtils, "-0XENt$")
__record_result__('test15467', 'FAILING', result)


# Test 15858
# --- translated method: test15858_dup1 ---
# Declared exception: java.lang.NumberFormatException
# java.text.Normalizer is not a valid number.
result = oracle_createNumber(NumberUtils, "java.text.Normalizer")
__record_result__('test15858', 'FAILING', result)


# Test 15101
# --- translated method: test15101 ---
# Declared exception: java.lang.NumberFormatException
# Y%D.3**asV;D>^Kj!z> is not a valid number.
result = oracle_createNumber(NumberUtils, "Y%D.3**asV;D>^Kj!z>")
__record_result__('test15101', 'FAILING', result)


# Test 13134
# --- translated method: test13134 ---
# Declared exception: java.lang.NumberFormatException
# IllegalAccessExceptQon occurred is not a valid number.
result = oracle_createNumber(NumberUtils, "IllegalAccessExceptQon occurred")
__record_result__('test13134', 'FAILING', result)


# Test 15407
# --- translated method: test15407 ---
# Declared exception: java.lang.NumberFormatException
# Kf is not a valid number.
result = oracle_createNumber(NumberUtils, "Kf")
__record_result__('test15407', 'FAILING', result)


# Test 14171
# --- translated method: test14171 ---
# Declared exception: java.lang.NumberFormatException
# e]k is not a valid number.
result = oracle_createNumber(NumberUtils, "e]k")
__record_result__('test14171', 'FAILING', result)


# Test 15530
# --- translated method: test15530 ---
# Declared exception: java.lang.NumberFormatException
# #.T9<k is not a valid number.
result = oracle_createNumber(NumberUtils, "#.T9<k")
__record_result__('test15530', 'FAILING', result)


# Test 15580
# --- translated method: test15580 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"Uzk9\"
result = oracle_createNumber(NumberUtils, "Uzk9")
__record_result__('test15580', 'FAILING', result)


# Test 13410
# --- translated method: test13410 ---
# Declared exception: java.lang.NumberFormatException
# D is not a valid number.
result = oracle_createNumber(NumberUtils, "D")
__record_result__('test13410', 'FAILING', result)


# Test 13114
# --- translated method: test13114 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "0_Z<9f8ec;RDxVq7W7")
__record_result__('test13114', 'FAILING', result)


# Test 15934
# --- translated method: test15934 ---
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
result = oracle_createNumber(NumberUtils, "")
__record_result__('test15934', 'FAILING', result)


# Test 12799
# --- translated method: test12799 ---
string0 = "QZS.m^s]z]B-dH2"
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "QZS.m^s]z]B-dH2")
__record_result__('test12799', 'FAILING', result)


# Test 13639
# --- translated method: test13639 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "*R~g%a.")
__record_result__('test13639', 'FAILING', result)


# Test 15919
# --- translated method: test15919 ---
# Declared exception: java.lang.NumberFormatException
# ]AU is not a valid number.
result = oracle_createNumber(NumberUtils, "]AU")
__record_result__('test15919', 'FAILING', result)


# Test 15576
# --- translated method: test15576 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbre%iation width is 4")
__record_result__('test15576', 'FAILING', result)


# Test 15805
# --- translated method: test15805 ---
byte0 = Byte(JByte(34))
numberUtils0 = NumberUtils()
string0 = "ENt$"
# Declared exception: java.lang.NumberFormatException
# ENt$ is not a valid number.
result = oracle_createNumber(NumberUtils, "ENt$")
__record_result__('test15805', 'FAILING', result)


# Test 14306
# --- translated method: test14306 ---
# Declared exception: java.lang.NumberFormatException
# 0XIllegalAccessExceptQon occurred is not a valid number.
result = oracle_createNumber(NumberUtils, "0XIllegalAccessExceptQon occurred")
__record_result__('test14306', 'FAILING', result)


# Test 8975
# --- translated method: test8975 ---
# Declared exception: java.lang.NumberFormatException
# -0X is not a valid number.
result = oracle_createNumber(NumberUtils, "-0X")
__record_result__('test8975', 'FAILING', result)


# Test 15453
# --- translated method: test15453 ---
short0 = Short(JShort(0))
number0 = NumberUtils.createNumber("0")
numberUtils0 = NumberUtils()
boolean0 = NumberUtils.isDigits("0")
integer0 = Integer(JInt(numberUtils0.INTEGER_ONE))
float0 = NumberUtils.toFloat("0", JFloat(0.0))
# Declared exception: java.lang.NumberFormatException
# (QE is not a valid number.
result = oracle_createNumber(NumberUtils, "(QE")
__record_result__('test15453', 'FAILING', result)


# Test 14307
# --- translated method: test14307 ---
# Declared exception: java.lang.NumberFormatException
# 0X--decompose is not a valid number.
result = oracle_createNumber(NumberUtils, "0X--decompose")
__record_result__('test14307', 'FAILING', result)


# Test 13542
# --- translated method: test13542 ---
# Declared exception: java.lang.NumberFormatException
# e is not a valid number.
result = oracle_createNumber(NumberUtils, "e")
__record_result__('test13542', 'FAILING', result)


# Test 15750
# --- translated method: test15750 ---
# Declared exception: java.lang.NumberFormatException
# -UD'XZb)=L is not a valid number.
result = oracle_createNumber(NumberUtils, "-UD'XZb)=L")
__record_result__('test15750', 'FAILING', result)


# Test 9785
# --- translated method: test9785 ---
number0 = NumberUtils.createNumber("0")
boolean0 = NumberUtils.isDigits("0")
# Declared exception: java.lang.NumberFormatException
# [x@p]t%< is not a valid number.
result = oracle_createNumber(NumberUtils, "[x@p]t%<")
__record_result__('test9785', 'FAILING', result)


# Test 7472
# --- translated method: test7472 ---
# Declared exception: java.lang.NumberFormatException
# _Kf-qHJxe is not a valid number.
result = oracle_createNumber(NumberUtils, "_Kf-qHJxe")
__record_result__('test7472', 'FAILING', result)


# Test 4988
# --- translated method: test4988 ---
string0 = "..."
int0 = NumberUtils.toInt("...")
boolean0 = NumberUtils.isDigits("+_8K")
long0 = (JLong(-450))
long1 = JLong(451)
long2 = NumberUtils.max((JLong(-1481)), JLong(0), JLong(4143))
byte0 = NumberUtils.min(JByte((-11)), JByte((-9)), JByte((-37)))
byte1 = Byte(JByte(85))
numberUtils0 = NumberUtils()
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "...")
__record_result__('test4988', 'FAILING', result)


# Test 4985
# --- translated method: test4985 ---
byteArray0 = JArray(JByte)(4)
byteArray0[3] = JByte(109)
int0 = NumberUtils.min(JInt(JByte(0)), 162, 2725)
boolean0 = NumberUtils.isNumber(JObject(None, JClass("java.lang.String")))
byte0 = Byte(JByte(69))
long0 = NumberUtils.min((JLong(-710)), (JLong(-710)), JLong(JByte(109)))
number0 = NumberUtils.createNumber("--decompose")
double0 = NumberUtils.max(2468.41276182, JDouble(JByte(69)), JDouble(JByte(69)))
long1 = NumberUtils.toLong("B(N~@]16{{r\"`k", JLong(0))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "6UyZv:e-3OF;6")
__record_result__('test4985', 'FAILING', result)


# Test 3604
# --- translated method: test3604 ---
string0 = "0_Z<9f8ec;RDxVq7W7"
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "0_Z<9f8ec;RDxVq7W7")
__record_result__('test16', 'FAILING', result)

# Test 12098
# --- translated method: test12098 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbreviation width is 4")
__record_result__('test12098', 'FAILING', result)


# Test 3158
# --- translated method: test3158 ---
boolean0 = NumberUtils.isNumber("Fx-0xq")
byteArray0 = JArray(JByte)(9)
byteArray0[0] = JByte(91)
byteArray0[1] = JByte(91)
byteArray0[2] = JByte(4)
byteArray0[3] = JByte((-3))
byteArray0[4] = JByte(91)
byteArray0[5] = JByte(91)
byteArray0[6] = JByte(91)
numberUtils0 = NumberUtils()
byte0 = NumberUtils.min(JByte((-21)), JByte(122), JByte((-3)))
int0 = NumberUtils.min((-275), JInt(JByte((-3))), (-1992))
numberUtils1 = NumberUtils()
string0 = "b?Xyy-?cSup{j~75"
string1 = "AD"
# Declared exception: java.lang.NumberFormatException
# AD is not a valid number.
result = oracle_createNumber(NumberUtils, "AD")
__record_result__('test3158', 'FAILING', result)

# Test 3053
# --- translated method: test3053 ---
short0 = NumberUtils.toShort("e]k")
short1 = NumberUtils.toShort("NFD", JShort(0))
# Declared exception: java.lang.NumberFormatException
# NFD is not a valid number.
result = oracle_createNumber(NumberUtils, "NFD")
__record_result__('test3053', 'FAILING', result)


# Test 3038
# --- translated method: test3038 ---
int0 = NumberUtils.min(109, 109, 51)
boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
byte0 = JByte(70)
byte1 = NumberUtils.min(JByte(70), JByte(108), JByte(14))
intArray0 = JArray(JInt)(18)
intArray0[0] = JInt(JByte(70))
intArray0[1] = 109
float0 = NumberUtils.toFloat("`i@1KN0WR7 2C=!I(")
boolean1 = NumberUtils.isDigits("-0x")
boolean2 = NumberUtils.isNumber("z=Mt7Ii3jO,zt")
long0 = NumberUtils.min(JLong(1), JLong(1756), JLong(3569))
long1 = NumberUtils.min(JLong(2055), JLong(979), (JLong(-2081)))
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
result = oracle_createNumber(NumberUtils, "-0x")
__record_result__('test3038', 'FAILING', result)


# Test 2780
# --- translated method: test2780 ---
float0 = NumberUtils.min((JFloat(-119.50555)), (JFloat(-119.50555)), (JFloat(-119.50555)))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
# Declared exception: java.lang.NumberFormatException
# }0e~}u16*,xGd$LQYQQ is not a valid number.
result = oracle_createNumber(NumberUtils, "}0e~}u16*,xGd$LQYQQ")
__record_result__('test2780', 'FAILING', result)

# Test 12098
# --- translated method: test12098 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbreviation width is 4")
__record_result__('test12098', 'FAILING', result)


# Test 3158
# --- translated method: test3158 ---
boolean0 = NumberUtils.isNumber("Fx-0xq")
byteArray0 = JArray(JByte)(9)
byteArray0[0] = JByte(91)
byteArray0[1] = JByte(91)
byteArray0[2] = JByte(4)
byteArray0[3] = JByte((-3))
byteArray0[4] = JByte(91)
byteArray0[5] = JByte(91)
byteArray0[6] = JByte(91)
numberUtils0 = NumberUtils()
byte0 = NumberUtils.min(JByte((-21)), JByte(122), JByte((-3)))
int0 = NumberUtils.min((-275), JInt(JByte((-3))), (-1992))
numberUtils1 = NumberUtils()
string0 = "b?Xyy-?cSup{j~75"
string1 = "AD"
# Declared exception: java.lang.NumberFormatException
# AD is not a valid number.
result = oracle_createNumber(NumberUtils, "AD")
__record_result__('test3158', 'FAILING', result)

# Test 3053
# --- translated method: test3053 ---
short0 = NumberUtils.toShort("e]k")
short1 = NumberUtils.toShort("NFD", JShort(0))
# Declared exception: java.lang.NumberFormatException
# NFD is not a valid number.
result = oracle_createNumber(NumberUtils, "NFD")
__record_result__('test3053', 'FAILING', result)


# Test 3038
# --- translated method: test3038 ---
int0 = NumberUtils.min(109, 109, 51)
boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
byte0 = JByte(70)
byte1 = NumberUtils.min(JByte(70), JByte(108), JByte(14))
intArray0 = JArray(JInt)(18)
intArray0[0] = JInt(JByte(70))
intArray0[1] = 109
float0 = NumberUtils.toFloat("`i@1KN0WR7 2C=!I(")
boolean1 = NumberUtils.isDigits("-0x")
boolean2 = NumberUtils.isNumber("z=Mt7Ii3jO,zt")
long0 = NumberUtils.min(JLong(1), JLong(1756), JLong(3569))
long1 = NumberUtils.min(JLong(2055), JLong(979), (JLong(-2081)))
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
result = oracle_createNumber(NumberUtils, "-0x")
__record_result__('test3038', 'FAILING', result)


# Test 3053
# --- translated method: test3053 ---
short0 = NumberUtils.toShort("e]k")
short1 = NumberUtils.toShort("NFD", JShort(0))
# Declared exception: java.lang.NumberFormatException
# NFD is not a valid number.
result = oracle_createNumber(NumberUtils, "NFD")
__record_result__('test3053', 'FAILING', result)


# Test 3038
# --- translated method: test3038 ---
int0 = NumberUtils.min(109, 109, 51)
boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
byte0 = JByte(70)
byte1 = NumberUtils.min(JByte(70), JByte(108), JByte(14))
intArray0 = JArray(JInt)(18)
intArray0[0] = JInt(JByte(70))
intArray0[1] = 109
float0 = NumberUtils.toFloat("`i@1KN0WR7 2C=!I(")
boolean1 = NumberUtils.isDigits("-0x")
boolean2 = NumberUtils.isNumber("z=Mt7Ii3jO,zt")
long0 = NumberUtils.min(JLong(1), JLong(1756), JLong(3569))
long1 = NumberUtils.min(JLong(2055), JLong(979), (JLong(-2081)))
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
result = oracle_createNumber(NumberUtils, "-0x")
__record_result__('test3038', 'FAILING', result)


# Test 2164
# --- translated method: test2164 ---
int0 = NumberUtils.min(102, 102, 51)
boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
byte0 = NumberUtils.min(JByte(70), JByte(108), JByte(14))
intArray0 = JArray(JInt)(18)
intArray0[0] = JInt(JByte(70))
intArray0[1] = 102
intArray0[2] = JInt(JByte(108))
intArray0[3] = JInt(JByte(70))
intArray0[4] = (-1740)
intArray0[5] = 51
intArray0[6] = 51
intArray0[7] = JInt(JByte(108))
int1 = Byte(JByte(14))
long0 = NumberUtils.min(JLong(70), JLong(JByte(70)), JLong(0))
# Declared exception: java.lang.NumberFormatException
# java.text.Normalizer is not available is not a valid number.
result = oracle_createNumber(NumberUtils, "java.text.Normalizer is not available")
__record_result__('test2164', 'FAILING', result)


# Test 1301
# --- translated method: test1301 ---
int0 = NumberUtils.min(JByte(5), JByte(10), JByte(-3122))
short0 = Short(JShort(0))
string0 = "0"
number0 = NumberUtils.createNumber("0")
float0 = NumberUtils.max((JFloat(-1.0)), (JFloat(-1.0)), JFloat((-3122)))
short1 = NumberUtils.toShort("0")
numberUtils0 = NumberUtils()
shortArray0 = JArray(JShort)(2)
shortArray0[0] = JShort(0)
byte0 = NumberUtils.min(JByte(69), JByte(numberUtils0.BYTE_ZERO), JByte((-110)))
int1 = NumberUtils.min(10, JInt(numberUtils0.BYTE_ONE), 2147483645)
numberUtils1 = NumberUtils()
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
result = oracle_createNumber(NumberUtils, "b?Xyy-?cSup{j~75")
__record_result__('test1301', 'FAILING', result)


# Test 1209
# --- translated method: test1209 ---
string0 = "e]k"
short0 = NumberUtils.toShort("e]k")
string1 = "-0Xvc6x%\"y@\"}]^atM/>S"
byte0 = JByte((-64))
byteArray0 = JArray(JByte)(3)
byteArray0[0] = JByte((-64))
byteArray0[1] = JByte((-64))
byteArray0[2] = JByte(89)
byte1 = NumberUtils.min(byteArray0)
byte2 = NumberUtils.max(byteArray0)
# Declared exception: java.lang.NumberFormatException
# e]k is not a valid number.
result = oracle_createNumber(NumberUtils, "e]k")
__record_result__('test1209', 'FAILING', result)


# Test 1209
# --- translated method: test1209 ---
string0 = "e]k"
short0 = NumberUtils.toShort("e]k")
string1 = "-0Xvc6x%\"y@\"}]^atM/>S"
byte0 = JByte((-64))
byteArray0 = JArray(JByte)(3)
byteArray0[0] = JByte((-64))
byteArray0[1] = JByte((-64))
byteArray0[2] = JByte(89)
byte1 = NumberUtils.min(byteArray0)
byte2 = NumberUtils.max(byteArray0)
# Declared exception: java.lang.NumberFormatException
# e]k is not a valid number.
result = oracle_createNumber(NumberUtils, "e]k")
__record_result__('test1209', 'FAILING', result)

# Test 1160
# --- translated method: test1160 ---
boolean0 = NumberUtils.isNumber("sG=2a$k'V\u0007*pd{9")
boolean1 = NumberUtils.isNumber("RQuS$n&H?a)J=gM6yKD")
byte0 = NumberUtils.min(JByte(68), JByte(0), JByte(29))
byte1 = Byte(JByte(29))
numberUtils0 = NumberUtils()
string0 = "[a"
# Declared exception: java.lang.NumberFormatException
# For input string: \"sG=2a$\"
result = oracle_createNumber(NumberUtils, "sG=2a$k'V\u0007*pd{9")
__record_result__('test1160', 'FAILING', result)

# Test 1132
# --- translated method: test1132 ---
short0 = NumberUtils.toShort("e]k")
# Declared exception: java.lang.NumberFormatException
# -0Xvc6x%\"y@\"}]^atM/>S is not a valid number.
result = oracle_createNumber(NumberUtils, "-0Xvc6x%\"y@\"}]^atM/>S")
__record_result__('test1132', 'FAILING', result)


# Test 712
# --- translated method: test712 ---
int0 = (-3107)
int1 = NumberUtils.min(JByte(5), JByte(10), JByte(-3107))
short0 = JShort(0)
string0 = "]#3M`"
short1 = Short(JShort(0))
string1 = "0x"
# Declared exception: java.lang.NumberFormatException
# For input string: \"\"
result = oracle_createNumber(NumberUtils, "0x")
__record_result__('test712', 'FAILING', result)


# Test 9245
# --- translated method: test9245 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"0~n\"
result = oracle_createNumber(NumberUtils, "0x0~n")
__record_result__('test9245', 'FAILING', result)


# Test 86
# --- translated method: test86 ---
byte0 = NumberUtils.min(JByte((-59)), JByte((-59)), JByte((-105)))
byte1 = NumberUtils.toByte("]#3M`")
byteArray0 = JArray(JByte)(4)
byteArray0[0] = JByte((-59))
byteArray0[1] = JByte((-105))
byteArray0[2] = JByte((-105))
byteArray0[3] = JByte((-105))
byte2 = NumberUtils.min(byteArray0)
numberUtils0 = NumberUtils()
boolean0 = NumberUtils.isNumber("]#3M`")
# Declared exception: java.lang.NumberFormatException
# ]#3M` is not a valid number.
result = oracle_createNumber(NumberUtils, "]#3M`")
__record_result__('test86', 'FAILING', result)


# Test 70
# --- translated method: test70 ---
string0 = "IllegalAccessException occurred"
# Declared exception: java.lang.NumberFormatException
# IllegalAccessException occurred is not a valid number.
result = oracle_createNumber(NumberUtils, "IllegalAccessException occurred")
__record_result__('test70', 'FAILING', result)

# Test 8177
# --- translated method: test8177 ---
# Declared exception: java.lang.NumberFormatException
# Abo}ting to protect against StackOverflowError - output of one loop is thj iput of another is not a valid number.
result = oracle_createNumber(NumberUtils, "Abo}ting to protect against StackOverflowError - output of one loop is thj iput of another")
__record_result__('test8177', 'FAILING', result)

# Test 8735
# --- translated method: test8735 ---
# Declared exception: java.lang.NumberFormatException
# IllegalAccessException occurred is not a valid number.
result = oracle_createNumber(NumberUtils, "IllegalAccessException occurred")
__record_result__('test8735', 'FAILING', result)


# Test 14
# --- translated method: test14 ---
double0 = NumberUtils.max(0.0, 2504.8, 0.0)
byte0 = NumberUtils.max(JByte(0), JByte(0), JByte(101))
intArray0 = JArray(JInt)(4)
intArray0[0] = JInt(JByte(101))
intArray0[1] = JInt(JByte(0))
intArray0[2] = JInt(JByte(0))
intArray0[3] = JInt(JByte(101))
int0 = NumberUtils.min(intArray0)
byteArray0 = JArray(JByte)(3)
byteArray0[0] = JByte(101)
byteArray0[1] = JByte(0)
byteArray0[2] = JByte(0)
byte1 = NumberUtils.max(byteArray0)
boolean0 = NumberUtils.isDigits("_lMgoJ 4m")
# Declared exception: java.lang.NumberFormatException
# _lMgoJ 4m is not a valid number.
result = oracle_createNumber(NumberUtils, "_lMgoJ 4m")
__record_result__('test14', 'FAILING', result)


# Test 12477
# --- translated method: test12477 ---
boolean0 = NumberUtils.isDigits("-0X8A1^W!Dq<d")
# Declared exception: java.lang.NumberFormatException
# -0X8A1^W!Dq<d is not a valid number.
result = oracle_createNumber(NumberUtils, "-0X8A1^W!Dq<d")
__record_result__('test12477', 'FAILING', result)


# Test 5634
# --- translated method: test5634 ---
# Declared exception: java.lang.NumberFormatException
# QZS.m^s]z]B-dHN is not a valid number.
result = oracle_createNumber(NumberUtils, "QZS.m^s]z]B-dHN")
__record_result__('test5634', 'FAILING', result)


# Test 12871
# --- translated method: test12871 ---
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
result = oracle_createNumber(NumberUtils, "-0X&d$0($J+5")
__record_result__('test12871', 'FAILING', result)


# Test 13762
# --- translated method: test13762 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, ".-!Cy&/I3v)Xl0")
__record_result__('test13762', 'FAILING', result)


# Test 9329
# --- translated method: test9329 ---
shortArray0 = JArray(JShort)(6)
shortArray0[0] = JShort(64)
shortArray0[1] = JShort((-2130))
shortArray0[2] = JShort((-1))
shortArray0[3] = JShort(8192)
shortArray0[4] = JShort(2287)
shortArray0[5] = JShort(3303)
short0 = NumberUtils.min(shortArray0)
# Declared exception: java.lang.NumberFormatException
# *UWS5IF is not a valid number.
result = oracle_createNumber(NumberUtils, "*UWS5IF")
__record_result__('test9329', 'FAILING', result)


# Test 12915
# --- translated method: test12915 ---
string0 = "nztH:RqVVF"
# Declared exception: java.lang.NumberFormatException
# nztH:RqVVF is not a valid number.
result = oracle_createNumber(NumberUtils, "nztH:RqVVF")
__record_result__('test12915', 'FAILING', result)


# Test 9916
# --- translated method: test9916 ---
# Declared exception: java.lang.NumberFormatException
# E|:j]DkM'=dqc[4$e is not a valid number.
result = oracle_createNumber(NumberUtils, "E|:j]DkM'=dqc[4$e")
__record_result__('test9916', 'FAILING', result)

