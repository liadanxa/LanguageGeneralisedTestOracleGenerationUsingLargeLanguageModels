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

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')
# Test 25514
# --- translated method: test25514 ---
# Declared exception: java.lang.NumberFormatException
# U7`]7FirVpD is not a valid number.
result = oracle_createNumber(NumberUtils, "U7`]7FirVpD")
__record_result__('test25514', 'FAILING', result)


# Test 23403
# --- translated method: test23403 ---
# Declared exception: java.lang.NumberFormatException
# 'f is not a valid number.
result = oracle_createNumber(NumberUtils, "'f")
__record_result__('test23403', 'FAILING', result)


# Test 19897
# --- translated method: test19897 ---
# Declared exception: java.lang.NumberFormatException
# >,6nI8&yr#CsYpA]F is not a valid number.
result = oracle_createNumber(NumberUtils, ">,6nI8&yr#CsYpA]F")
__record_result__('test19897', 'FAILING', result)


# Test 25237
# --- translated method: test25237 ---
# Declared exception: java.lang.NumberFormatException
# Array cannot be empty. is not a valid number.
result = oracle_createNumber(NumberUtils, "Array cannot be empty.")
__record_result__('test25237', 'FAILING', result)


# Test 25006
# --- translated method: test25006 ---
# Declared exception: java.lang.NumberFormatException
# 0De.ects4J_BugReport_Violation] is not a valid number.
result = oracle_createNumber(NumberUtils, "0De.ects4J_BugReport_Violation]")
__record_result__('test25006', 'FAILING', result)


# Test 21730
# --- translated method: test21730 ---
# Declared exception: java.lang.NumberFormatException
# defects4j.instrumentation.enabled is not a valid number.
result = oracle_createNumber(NumberUtils, "defects4j.instrumentation.enabled")
__record_result__('test21730', 'FAILING', result)


# Test 25667
# --- translated method: test25667 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_createNumber(NumberUtils, "---0x(?: s|[s&&g^ ]])s*")
__record_result__('test25667', 'FAILING', result)

# Test 24567
# --- translated method: test24567 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-sZ\"
result = oracle_createNumber(NumberUtils, "-0XsZ")
__record_result__('test24567', 'FAILING', result)


# Test 19850
# --- translated method: test19850 ---
string0 = None
integer0 = NumberUtils.createInteger(None)
# Declared exception: java.lang.NumberFormatException
# For input string: \"{1b]w0gqsvkfwRL\"
result = oracle_createNumber(NumberUtils, "0X{1b]w0gqsvkfwRL")
__record_result__('test19850', 'FAILING', result)


# Test 16909
# --- translated method: test16909 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-B*AKeRm8\"
result = oracle_createNumber(NumberUtils, "-0xB*AKeRm8")
__record_result__('test16909', 'FAILING', result)


# Test 16909
# --- translated method: test16909 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-B*AKeRm8\"
result = oracle_createNumber(NumberUtils, "-0xB*AKeRm8")
__record_result__('test16909', 'FAILING', result)


# Test 25706
# --- translated method: test25706 ---
# Declared exception: java.lang.NumberFormatException
# -e-0x(w s|[?&&g^ ]])s* is not a valid number.
result = oracle_createNumber(NumberUtils, "-e-0x(w s|[?&&g^ ]])s*")
__record_result__('test25706', 'FAILING', result)


# Test 25356
# --- translated method: test25356 ---
# Declared exception: java.lang.NumberFormatException
# >,enI8&yr#CsYpC]F is not a valid number.
result = oracle_createNumber(NumberUtils, ">,enI8&yr#CsYpC]F")
__record_result__('test25356', 'FAILING', result)


# Test 20415
# --- translated method: test20415 ---
# Declared exception: java.lang.NumberFormatException
# ef is not a valid number.
result = oracle_createNumber(NumberUtils, "ef")
__record_result__('test20415', 'FAILING', result)


# Test 25734
# --- translated method: test25734 ---
# Declared exception: java.lang.NumberFormatException
# Strings must not benull is not a valid number.
result = oracle_createNumber(NumberUtils, "Strings must not benull")
__record_result__('test25734', 'FAILING', result)


# Test 23693
# --- translated method: test23693 ---
# Declared exception: java.lang.NumberFormatException
# 0C6tOC{.RkE@bN:Np is not a valid number.
result = oracle_createNumber(NumberUtils, "0C6tOC{.RkE@bN:Np")
__record_result__('test23693', 'FAILING', result)


# Test 23762
# --- translated method: test23762 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "!-S!ei]79")
__record_result__('test23762', 'FAILING', result)


# Test 25645
# --- translated method: test25645 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "- uy!ztWnE7bfA89")
__record_result__('test25645', 'FAILING', result)


# Test 24699
# --- translated method: test24699 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbreviation width is 4")
__record_result__('test24699', 'FAILING', result)


# Test 23490
# --- translated method: test23490 ---
# Declared exception: java.lang.NumberFormatException
# /- is not a valid number.
result = oracle_createNumber(NumberUtils, "/-")
__record_result__('test23490', 'FAILING', result)


# Test 24192
# --- translated method: test24192 ---
# Declared exception: java.lang.NumberFormatException
# Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
result = oracle_createNumber(NumberUtils, "Aborting to protect against StackOverflowError - output of one loop is the input of another")
__record_result__('test24192', 'FAILING', result)


# Test 25300
# --- translated method: test25300 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "X5!,2.A~e8")
__record_result__('test25300', 'FAILING', result)


# Test 10288
# --- translated method: test10288 ---
float0 = NumberUtils.toFloat("94")
number0 = NumberUtils.createNumber("94")
byte0 = NumberUtils.toByte("94")
# Declared exception: java.lang.NumberFormatException
# org.apache.commons.lang3.math.NumberUtils is not a valid number.
result = oracle_createNumber(NumberUtils, "org.apache.commons.lang3.math.NumberUtils")
__record_result__('test10288', 'FAILING', result)


# Test 15835
# --- translated method: test15835 ---
# Declared exception: java.lang.NumberFormatException
# +q.44h!&\"<eD:dk: is not a valid number.
result = oracle_createNumber(NumberUtils, "+q.44h!&\"<eD:dk:")
__record_result__('test15835', 'FAILING', result)


# Test 25238
# --- translated method: test25238 ---
string0 = "%0xThe Array must not be nuYl"
# Declared exception: java.lang.NumberFormatException
# %0xThe Array must not be nuYl is not a valid number.
result = oracle_createNumber(NumberUtils, "%0xThe Array must not be nuYl")
__record_result__('test25238', 'FAILING', result)


# Test 21710
# --- translated method: test21710 ---
# Declared exception: java.lang.NumberFormatException
# EEE8$j5hQGuXX>; is not a valid number.
result = oracle_createNumber(NumberUtils, "EEE8$j5hQGuXX>;")
__record_result__('test21710', 'FAILING', result)


# Test 25720
# --- translated method: test25720 ---
# Declared exception: java.lang.NumberFormatException
# [D is not a valid number.
result = oracle_createNumber(NumberUtils, "[D")
__record_result__('test25720', 'FAILING', result)


# Test 22959
# --- translated method: test22959 ---
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
result = oracle_createNumber(NumberUtils, "/-=1")
__record_result__('test22959', 'FAILING', result)


# Test 25735
# --- translated method: test25735 ---
# Declared exception: java.lang.NumberFormatException
# .NzOE%d is not a valid number.
result = oracle_createNumber(NumberUtils, ".NzOE%d")
__record_result__('test25735', 'FAILING', result)


# Test 7667
# --- translated method: test7667 ---
long0 = (JLong(-37))
long1 = NumberUtils.max(JLong(1055), (JLong(-5522)), (JLong(-37)))
string0 = ".T-Z_0Q3'BT}bl"
# Declared exception: java.lang.NumberFormatException
# For input string: \"T|#2bR^\"
result = oracle_createNumber(NumberUtils, "T|#2bR^PF HP\"*v6")
__record_result__('test7667', 'FAILING', result)


# Test 21173
# --- translated method: test21173 ---
# Declared exception: java.lang.NumberFormatException
# X!.Ae is not a valid number.
result = oracle_createNumber(NumberUtils, "X!.Ae")
__record_result__('test21173', 'FAILING', result)


# Test 25566
# --- translated method: test25566 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "...")
__record_result__('test25566', 'FAILING', result)


# Test 19569
# --- translated method: test19569 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "-.?..")
__record_result__('test19569', 'FAILING', result)


# Test 25424
# --- translated method: test25424 ---
# Declared exception: java.lang.NumberFormatException
# \"7>]7FirVpD is not a valid number.
result = oracle_createNumber(NumberUtils, "\"7>]7FirVpD")
__record_result__('test25424', 'FAILING', result)


# Test 20136
# --- translated method: test20136 ---
# Declared exception: java.lang.NumberFormatException
# D is not a valid number.
result = oracle_createNumber(NumberUtils, "D")
__record_result__('test20136', 'FAILING', result)


# Test 5436
# --- translated method: test5436 ---
string0 = "jsBx'HXZqe"
# Declared exception: java.lang.NumberFormatException
# jsBx'HXZqe is not a valid number.
result = oracle_createNumber(NumberUtils, "jsBx'HXZqe")
__record_result__('test5436', 'FAILING', result)


# Test 5006
# --- translated method: test5006 ---
result = oracle_createNumber(NumberUtils, None)
# __record_result__('test5006', 'FAILING', result)


# Test 3961
# --- translated method: test3961 ---
byte0 = Byte(JByte(74))
int0 = NumberUtils.toInt("jF{G<wWlELnZ8G}9", JInt(JByte(74)))
int1 = NumberUtils.toInt("jF{G<wWlELnZ8G}9")
byte1 = Byte(JByte(48))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "jF{G<wWlELnZ8G}9")
__record_result__('test3961', 'FAILING', result)


# Test 6752
# --- translated method: test6752 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "B*AKeRm8")
__record_result__('test6752', 'FAILING', result)


# Test 2984
# --- translated method: test2984 ---
float0 = NumberUtils.toFloat("w;~o!/")
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
result = oracle_createNumber(NumberUtils, "-0x")
__record_result__('test2984', 'FAILING', result)


# Test 23762
# --- translated method: test23762 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "!-S!ei]79")
__record_result__('test23762', 'FAILING', result)


# Test 25645
# --- translated method: test25645 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "- uy!ztWnE7bfA89")
__record_result__('test25645', 'FAILING', result)


# Test 24699
# --- translated method: test24699 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbreviation width is 4")
__record_result__('test24699', 'FAILING', result)


# Test 23490
# --- translated method: test23490 ---
# Declared exception: java.lang.NumberFormatException
# /- is not a valid number.
result = oracle_createNumber(NumberUtils, "/-")
__record_result__('test23490', 'FAILING', result)


# Test 24192
# --- translated method: test24192 ---
# Declared exception: java.lang.NumberFormatException
# Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
result = oracle_createNumber(NumberUtils, "Aborting to protect against StackOverflowError - output of one loop is the input of another")
__record_result__('test24192', 'FAILING', result)


# Test 25300
# --- translated method: test25300 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "X5!,2.A~e8")
__record_result__('test25300', 'FAILING', result)


# Test 10288
# --- translated method: test10288 ---
float0 = NumberUtils.toFloat("94")
number0 = NumberUtils.createNumber("94")
byte0 = NumberUtils.toByte("94")
# Declared exception: java.lang.NumberFormatException
# org.apache.commons.lang3.math.NumberUtils is not a valid number.
result = oracle_createNumber(NumberUtils, "org.apache.commons.lang3.math.NumberUtils")
__record_result__('test10288', 'FAILING', result)


# Test 15835
# --- translated method: test15835 ---
# Declared exception: java.lang.NumberFormatException
# +q.44h!&\"<eD:dk: is not a valid number.
result = oracle_createNumber(NumberUtils, "+q.44h!&\"<eD:dk:")
__record_result__('test15835', 'FAILING', result)


# Test 25238
# --- translated method: test25238 ---
string0 = "%0xThe Array must not be nuYl"
# Declared exception: java.lang.NumberFormatException
# %0xThe Array must not be nuYl is not a valid number.
result = oracle_createNumber(NumberUtils, "%0xThe Array must not be nuYl")
__record_result__('test25238', 'FAILING', result)


# Test 21710
# --- translated method: test21710 ---
# Declared exception: java.lang.NumberFormatException
# EEE8$j5hQGuXX>; is not a valid number.
result = oracle_createNumber(NumberUtils, "EEE8$j5hQGuXX>;")
__record_result__('test21710', 'FAILING', result)


# Test 25720
# --- translated method: test25720 ---
# Declared exception: java.lang.NumberFormatException
# [D is not a valid number.
result = oracle_createNumber(NumberUtils, "[D")
__record_result__('test25720', 'FAILING', result)


# Test 22959
# --- translated method: test22959 ---
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
result = oracle_createNumber(NumberUtils, "/-=1")
__record_result__('test22959', 'FAILING', result)


# Test 25735
# --- translated method: test25735 ---
# Declared exception: java.lang.NumberFormatException
# .NzOE%d is not a valid number.
result = oracle_createNumber(NumberUtils, ".NzOE%d")
__record_result__('test25735', 'FAILING', result)


# Test 7667
# --- translated method: test7667 ---
long0 = (JLong(-37))
long1 = NumberUtils.max(JLong(1055), (JLong(-5522)), (JLong(-37)))
string0 = ".T-Z_0Q3'BT}bl"
# Declared exception: java.lang.NumberFormatException
# For input string: \"T|#2bR^\"
result = oracle_createNumber(NumberUtils, "T|#2bR^PF HP\"*v6")
__record_result__('test7667', 'FAILING', result)

# Test 21173
# --- translated method: test21173 ---
# Declared exception: java.lang.NumberFormatException
# X!.Ae is not a valid number.
result = oracle_createNumber(NumberUtils, "X!.Ae")
__record_result__('test21173', 'FAILING', result)


# Test 25566
# --- translated method: test25566 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "...")
__record_result__('test25566', 'FAILING', result)


# Test 19569
# --- translated method: test19569 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "-.?..")
__record_result__('test19569', 'FAILING', result)


# Test 25424
# --- translated method: test25424 ---
# Declared exception: java.lang.NumberFormatException
# \"7>]7FirVpD is not a valid number.
result = oracle_createNumber(NumberUtils, "\"7>]7FirVpD")
__record_result__('test25424', 'FAILING', result)


# Test 20136
# --- translated method: test20136 ---
# Declared exception: java.lang.NumberFormatException
# D is not a valid number.
result = oracle_createNumber(NumberUtils, "D")
__record_result__('test20136', 'FAILING', result)


# Test 5436
# --- translated method: test5436 ---
string0 = "jsBx'HXZqe"
# Declared exception: java.lang.NumberFormatException
# jsBx'HXZqe is not a valid number.
result = oracle_createNumber(NumberUtils, "jsBx'HXZqe")
__record_result__('test5436', 'FAILING', result)


# Test 3961
# --- translated method: test3961 ---
byte0 = Byte(JByte(74))
int0 = NumberUtils.toInt("jF{G<wWlELnZ8G}9", JInt(JByte(74)))
int1 = NumberUtils.toInt("jF{G<wWlELnZ8G}9")
byte1 = Byte(JByte(48))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "jF{G<wWlELnZ8G}9")
__record_result__('test3961', 'FAILING', result)


# Test 6752
# --- translated method: test6752 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "B*AKeRm8")
__record_result__('test6752', 'FAILING', result)


# Test 2984
# --- translated method: test2984 ---
float0 = NumberUtils.toFloat("w;~o!/")
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
result = oracle_createNumber(NumberUtils, "-0x")
__record_result__('test2984', 'FAILING', result)


# Test 2038
# --- translated method: test2038 ---
boolean0 = NumberUtils.isDigits("<F")
int0 = Integer((-709))
integer0 = Integer((-709))
# Declared exception: java.lang.NumberFormatException
# <F is not a valid number.
result = oracle_createNumber(NumberUtils, "<F")
__record_result__('test2038', 'FAILING', result)


# Test 1778
# --- translated method: test1778 ---
boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^")
boolean1 = NumberUtils.isDigits("!8wSV=(GLMW^")
long0 = JLong(925)
long1 = NumberUtils.max(JLong(925), JLong(925), JLong(925))
byte0 = JByte(61)
byte1 = Byte(JByte(61))
doubleArray0 = JArray(JDouble)(3)
doubleArray0[2] = JDouble(JByte(byte1))
double0 = NumberUtils.min(doubleArray0)
# Declared exception: java.lang.NumberFormatException
# For input string: \"\"
result = oracle_createNumber(NumberUtils, "0x")
__record_result__('test1778', 'FAILING', result)


# Test 1588
# --- translated method: test1588 ---
boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^")
boolean1 = NumberUtils.isDigits("!8wSV=(GLMW^")
long0 = NumberUtils.max(JLong(925), JLong(925), JLong(925))
byte0 = Byte(JByte(61))
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = JDouble(JByte(byte0))
doubleArray0[1] = JDouble(JByte(byte0))
doubleArray0[2] = JDouble(JByte(byte0))
float0 = NumberUtils.toFloat("!8wSV=(GLMW^")
# Declared exception: java.lang.NumberFormatException
# For input string: \"-.K?cKsFFA_`+\"
result = oracle_createNumber(NumberUtils, "-0X.K?cKsFFA_`+")
__record_result__('test1588', 'FAILING', result)


# Test 5204
# --- translated method: test5204 ---
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
result = oracle_createNumber(NumberUtils, " 2~y;:]+:[F^u6n-U7")
__record_result__('test5204', 'FAILING', result)


# Test 1261
# --- translated method: test1261 ---
float0 = NumberUtils.toFloat("94")
number0 = NumberUtils.createNumber(None)
# Declared exception: java.lang.NumberFormatException
# For input string: \"!A]FN&!/;\"
result = oracle_createNumber(NumberUtils, "0X!A]FN&!/;")
__record_result__('test1261', 'FAILING', result)


# Test 559
# --- translated method: test559 ---
longArray0 = JArray(JLong)(7)
longArray0[0] = JLong(1660)
float0 = NumberUtils.toFloat("S?6cY16YXZ")
# Declared exception: java.lang.NumberFormatException
# !A]FN&!/; is not a valid number.
result = oracle_createNumber(NumberUtils, "!A]FN&!/;")
__record_result__('test559', 'FAILING', result)


# Test 291
# --- translated method: test291 ---
byte0 = NumberUtils.max(JByte(1), JByte((-113)), JByte((-113)))
float0 = NumberUtils.toFloat(None)
# Declared exception: java.lang.NumberFormatException
# org.apache.commons.lang3.StringUtils is not a valid number.
result = oracle_createNumber(NumberUtils, "org.apache.commons.lang3.StringUtils")
__record_result__('test291', 'FAILING', result)


# Test 3078
# --- translated method: test3078 ---
# Declared exception: java.lang.NumberFormatException
# Strings must not be null is not a valid number.
result = oracle_createNumber(NumberUtils, "Strings must not be None")
__record_result__('test3078', 'FAILING', result)


# Test 3596
# --- translated method: test3596 ---
# Declared exception: java.lang.NumberFormatException
# org.apache.co9mons.lang3.StringUtils is not a valid number.
result = oracle_createNumber(NumberUtils, "org.apache.co9mons.lang3.StringUtils")
__record_result__('test3596', 'FAILING', result)


# Test 212
# --- translated method: test212 ---
boolean0 = NumberUtils.isDigits(")q")
int0 = NumberUtils.toInt(")q")
int1 = 2385
int2 = 2905
# Declared exception: java.lang.NumberFormatException
# .K?cKsFFA_`+ is not a valid number.
result = oracle_createNumber(NumberUtils, ".K?cKsFFA_`+")
__record_result__('test212', 'FAILING', result)


# Test 132
# --- translated method: test132 ---
boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^")
boolean1 = NumberUtils.isDigits("!8wSV=(GLMW^")
long0 = JLong(925)
long1 = JLong(925)
long2 = NumberUtils.max(JLong(925), JLong(925), JLong(925))
byte0 = NumberUtils.toByte("!8wSV=(GLMW^", JByte(61))
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = JDouble(JLong(925))
doubleArray0[1] = JDouble(JByte(61))
doubleArray0[2] = JDouble(JByte(61))
double0 = NumberUtils.min(doubleArray0)
# Declared exception: java.lang.NumberFormatException
# For input string: \"\"
result = oracle_createNumber(NumberUtils, "0x")
__record_result__('test132', 'FAILING', result)


# Test 3199
# --- translated method: test3199 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
result = oracle_createNumber(NumberUtils, "-0X")
__record_result__('test3199', 'FAILING', result)


# Test 24
# --- translated method: test24 ---
float0 = NumberUtils.toFloat("--")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test24', 'FAILING', result)

# Test 3388
# --- translated method: test3388 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_createNumber(NumberUtils, "---0x(?: s|[s&&[^ ]])s*")
__record_result__('test3388', 'FAILING', result)

# Test 19576
# --- translated method: test19576 ---
# Declared exception: java.lang.NumberFormatException
# Fh+ZbF is not a valid number.
result = oracle_createNumber(NumberUtils, "Fh+ZbF")
__record_result__('test19576', 'FAILING', result)


# Test 18036
# --- translated method: test18036 ---
string0 = ")F"
# Declared exception: java.lang.NumberFormatException
# )F is not a valid number.
result = oracle_createNumber(NumberUtils, ")F")
__record_result__('test18036', 'FAILING', result)


# Test 17346
# --- translated method: test17346 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "8Je7")
__record_result__('test17346', 'FAILING', result)


# Test 20459
# --- translated method: test20459 ---
# Declared exception: java.lang.NumberFormatException
# oJJ4o\"KYZ>4=`9=ER3D is not a valid number.
result = oracle_createNumber(NumberUtils, "oJJ4o\"KYZ>4=`9=ER3D")
__record_result__('test20459', 'FAILING', result)


# Test 21377
# --- translated method: test21377 ---
# Declared exception: java.lang.NumberFormatException
# FI[V.9K6w9K?8\"(J.Ew is not a valid number.
result = oracle_createNumber(NumberUtils, "FI[V.9K6w9K?8\"(J.Ew")
__record_result__('test21377', 'FAILING', result)


# Test 18822
# --- translated method: test18822 ---
# Declared exception: java.lang.NumberFormatException
# is not a valid number. is not a valid number.
result = oracle_createNumber(NumberUtils, " is not a valid number.")
__record_result__('test18822', 'FAILING', result)


# Test 17876
# --- translated method: test17876 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-0At,<ld8\"
result = oracle_createNumber(NumberUtils, "-0X0At,<ld8")
__record_result__('test17876', 'FAILING', result)


# Test 17739
# --- translated method: test17739 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \".BOq>\"
result = oracle_createNumber(NumberUtils, "0X.BOq>")
__record_result__('test17739', 'FAILING', result)


# Test 13853
# --- translated method: test13853 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-J|1\"
result = oracle_createNumber(NumberUtils, "-0xJ|1")
__record_result__('test13853', 'FAILING', result)


# Test 16479
# --- translated method: test16479 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-0Atd,<ld8\"
result = oracle_createNumber(NumberUtils, "-0X0Atd,<ld8")
__record_result__('test16479', 'FAILING', result)


# Test 18625
# --- translated method: test18625 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"->At,<ld8\"
result = oracle_createNumber(NumberUtils, "-0X>At,<ld8")
__record_result__('test18625', 'FAILING', result)


# Test 21167
# --- translated method: test21167 ---
# Declared exception: java.lang.NumberFormatException
# E* is not a valid number.
result = oracle_createNumber(NumberUtils, "E*")
__record_result__('test21167', 'FAILING', result)


# Test 20368
# --- translated method: test20368 ---
# Declared exception: java.lang.NumberFormatException
# -3x/=EFVu~5zc\"-)ez is not a valid number.
result = oracle_createNumber(NumberUtils, "-3x/=EFVu~5zc\"-)ez")
__record_result__('test20368', 'FAILING', result)


# Test 21312
# --- translated method: test21312 ---
# Declared exception: java.lang.NumberFormatException
# Fh+,bj|F is not a valid number.
result = oracle_createNumber(NumberUtils, "Fh+,bj|F")
__record_result__('test21312', 'FAILING', result)


# Test 21666
# --- translated method: test21666 ---
# Declared exception: java.lang.NumberFormatException
# VacEu? is not a valid number.
result = oracle_createNumber(NumberUtils, "VacEu?")
__record_result__('test21666', 'FAILING', result)


# Test 21260
# --- translated method: test21260 ---
# Declared exception: java.lang.NumberFormatException
# '0<\"4#2eVPj+ is not a valid number.
result = oracle_createNumber(NumberUtils, "'0<\"4#2eVPj+")
__record_result__('test21260', 'FAILING', result)


# Test 20109
# --- translated method: test20109 ---
# Declared exception: java.lang.NumberFormatException
# '08<\"4#2eVPj+ is not a valid number.
result = oracle_createNumber(NumberUtils, "'08<\"4#2eVPj+")
__record_result__('test20109', 'FAILING', result)


# Test 18807
# --- translated method: test18807 ---
# Declared exception: java.lang.NumberFormatException
# KLV~Ya`=9iSE-Ef is not a valid number.
result = oracle_createNumber(NumberUtils, "KLV~Ya`=9iSE-Ef")
__record_result__('test18807', 'FAILING', result)


# Test 19735
# --- translated method: test19735 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "2EOt5r`Ju^=3")
__record_result__('test19735', 'FAILING', result)


# Test 20095
# --- translated method: test20095 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, ".")
__record_result__('test20095', 'FAILING', result)


# Test 21672
# --- translated method: test21672 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "i%EOt5rJ1^=3")
__record_result__('test21672', 'FAILING', result)


# Test 21170
# --- translated method: test21170 ---
string0 = "0-wO-G4X~\\Ov,>*"
# Declared exception: java.lang.NumberFormatException
# 0-wO-G4X~Ov,>* is not a valid number.
result = oracle_createNumber(NumberUtils, "0-wO-G4X~Ov,>*")
__record_result__('test21170', 'FAILING', result)


# Test 20025
# --- translated method: test20025 ---
# Declared exception: java.lang.NumberFormatException
# org.apache.commons.lang3.StringUtils is not a valid number.
result = oracle_createNumber(NumberUtils, "org.apache.commons.lang3.StringUtils")
__record_result__('test20025', 'FAILING', result)


# Test 17575
# --- translated method: test17575 ---
# Declared exception: java.lang.NumberFormatException
# FI/V.36w!?8\"(J:Ew is not a valid number.
result = oracle_createNumber(NumberUtils, "FI/V.36w!?8\"(J:Ew")
__record_result__('test17575', 'FAILING', result)


# Test 14770
# --- translated method: test14770 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"((8\"
result = oracle_createNumber(NumberUtils, "-0((8")
__record_result__('test14770', 'FAILING', result)


# Test 16596
# --- translated method: test16596 ---
# Declared exception: java.lang.NumberFormatException
# -l is not a valid number.
result = oracle_createNumber(NumberUtils, "-l")
__record_result__('test16596', 'FAILING', result)


# Test 19470
# --- translated method: test19470 ---
# Declared exception: java.lang.NumberFormatException
# E*1%TLg`a<Qu\"Q is not a valid number.
result = oracle_createNumber(NumberUtils, "E*1%TLg`a<Qu\"Q")
__record_result__('test19470', 'FAILING', result)


# Test 21086
# --- translated method: test21086 ---
# Declared exception: java.lang.NumberFormatException
# .- is not a valid number.
result = oracle_createNumber(NumberUtils, ".-")
__record_result__('test21086', 'FAILING', result)


# Test 21350
# --- translated method: test21350 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test21350', 'FAILING', result)

# Test 17219
# --- translated method: test17219 ---
# Declared exception: java.lang.NumberFormatException
# oJKJ4o\"YZ>4=`9=E3D is not a valid number.
result = oracle_createNumber(NumberUtils, "oJKJ4o\"YZ>4=`9=E3D")
__record_result__('test17219', 'FAILING', result)


# Test 19330
# --- translated method: test19330 ---
boolean0 = NumberUtils.isNumber("0X'")
# Declared exception: java.lang.NumberFormatException
# 10.rJIllUSN is not a valid number.
result = oracle_createNumber(NumberUtils, "10.rJIllUSN")
__record_result__('test19330', 'FAILING', result)


# Test 17359
# --- translated method: test17359 ---
# Declared exception: java.lang.NumberFormatException
# -x/=EFVu~zc\"-)ez is not a valid number.
result = oracle_createNumber(NumberUtils, "-x/=EFVu~zc\"-)ez")
__record_result__('test17359', 'FAILING', result)


# Test 5295
# --- translated method: test5295 ---
string0 = "Minimum abbreviation width is 4"
short0 = Short(JShort((-493)))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "Minimum abbreviation width is 4")
__record_result__('test5295', 'FAILING', result)


# Test 4538
# --- translated method: test4538 ---
string0 = "FI[V.3K6w9K?8\"(JYEw"
# Declared exception: java.lang.NumberFormatException
# FI[V.3K6w9K?8\"(JYEw is not a valid number.
result = oracle_createNumber(NumberUtils, "FI[V.3K6w9K?8\"(JYEw")
__record_result__('test4538', 'FAILING', result)


# Test 10288
# --- translated method: test10288_dup1 ---
# Declared exception: java.lang.NumberFormatException
# FI[V.3K6w9K?8\"(JYEw is not a valid number.
result = oracle_createNumber(NumberUtils, "FI[V.3K6w9K?8\"(JYEw")
__record_result__('test10288', 'FAILING', result)


# Test 4189
# --- translated method: test4189 ---
short0 = NumberUtils.toShort("Aborting to protect against StackOverflowErro - output o one loop is Fhe input of another", JShort((-646)))
# Declared exception: java.lang.NumberFormatException
# For input string: \"(8mU8<ACuqZVZ[quc\"
result = oracle_createNumber(NumberUtils, "0X(8mU8<ACuqZVZ[quc")
__record_result__('test4189', 'FAILING', result)


# Test 4082
# --- translated method: test4082 ---
byteArray0 = JArray(JByte)(4)
byteArray0[0] = JByte((-1))
byte0 = NumberUtils.max(byteArray0)
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
result = oracle_createNumber(NumberUtils, "...")
__record_result__('test4082', 'FAILING', result)


# Test 10902
# --- translated method: test10902 ---
# Declared exception: java.lang.NumberFormatException
# Z)F>L#I*e<hs:Vhf is not a valid number.
result = oracle_createNumber(NumberUtils, "Z)F>L#I*e<hs:Vhf")
__record_result__('test10902', 'FAILING', result)


# Test 2239
# --- translated method: test2239 ---
int1 = (-1572)
short0 = JShort(0)
short1 = NumberUtils.toShort("-0xi;wxXaw?", JShort(0))
# Declared exception: java.lang.NumberFormatException
# Array cannot be empty. is not a valid number.
result = oracle_createNumber(NumberUtils, "Array cannot be empty.")
__record_result__('test2239', 'FAILING', result)


# Test 10902
# --- translated method: test10902 ---
# Declared exception: java.lang.NumberFormatException
# Z)F>L#I*e<hs:Vhf is not a valid number.
result = oracle_createNumber(NumberUtils, "Z)F>L#I*e<hs:Vhf")
__record_result__('test10902', 'FAILING', result)


# Test 2239
# --- translated method: test2239 ---
int1 = (-1572)
short0 = JShort(0)
short1 = NumberUtils.toShort("-0xi;wxXaw?", JShort(0))
# Declared exception: java.lang.NumberFormatException
# Array cannot be empty. is not a valid number.
result = oracle_createNumber(NumberUtils, "Array cannot be empty.")
__record_result__('test2239', 'FAILING', result)


# Test 1691
# --- translated method: test1691 ---
byteArray0 = JArray(JByte)(4)
byteArray0[0] = JByte((-1))
byteArray0[1] = JByte((-22))
byteArray0[2] = JByte(57)
byteArray0[3] = JByte((-64))
byte0 = NumberUtils.min(byteArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_createNumber(NumberUtils, "--")
__record_result__('test1691', 'FAILING', result)

# Test 1189
# --- translated method: test1189 ---
short0 = JShort((-1348))
short1 = NumberUtils.max(JShort(1337), JShort((-1348)), JShort((-64)))
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = JDouble(JShort((-64)))
short2 = JShort(0)
short3 = NumberUtils.toShort("0x", JShort(1337))
# Declared exception: java.lang.NumberFormatException
# For input string: \"\"
result = oracle_createNumber(NumberUtils, "0x")
__record_result__('test1189', 'FAILING', result)


# Test 490
# --- translated method: test490 ---
byteArray0 = JArray(JByte)(4)
byteArray0[0] = JByte((-1))
byteArray0[1] = JByte((-22))
byte0 = JByte(57)
byteArray0[2] = JByte(57)
byte1 = JByte((-64))
byteArray0[3] = JByte((-64))
byte2 = NumberUtils.min(byteArray0)
string0 = "Aborting to protect against StackOverflowError - output of one loop is the input of another"
# Declared exception: java.lang.NumberFormatException
# Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
result = oracle_createNumber(NumberUtils, "Aborting to protect against StackOverflowError - output of one loop is the input of another")
__record_result__('test490', 'FAILING', result)


# Test 4802
# --- translated method: test4802 ---
# Declared exception: java.lang.NumberFormatException
# Aborting to protect against StackOverflowErro - output o one loop is Fhe input of another is not a valid number.
result = oracle_createNumber(NumberUtils, "Aborting to protect against StackOverflowErro - output o one loop is Fhe input of another")
__record_result__('test4802', 'FAILING', result)


# Test 9546
# --- translated method: test9546 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"n4\"
result = oracle_createNumber(NumberUtils, "n4")
__record_result__('test9546', 'FAILING', result)

