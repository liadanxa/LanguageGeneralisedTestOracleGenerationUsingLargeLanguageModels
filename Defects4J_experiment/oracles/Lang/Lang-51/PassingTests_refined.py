import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-51b-bundle"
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
from org.apache.commons.lang import BooleanUtils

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
# Test 16757
# --- translated method: test16757 ---
boolean0 = BooleanUtils.toBooleanObject(89, 89, 89, 89)
string0 = BooleanUtils.toStringOnOff(boolean0)
result = oracle_toBoolean(BooleanUtils, "TL^;")
__record_result__('test16757', 'PASSING', result)

# Test 16076
# --- translated method: test16076 ---
boolean0 = BooleanUtils.toBoolean("tj^")
integer0 = Integer((-634))
integer1 = Integer((-634))
boolean1 = BooleanUtils.toBooleanObject(integer1)
string0 = BooleanUtils.toStringOnOff(boolean1)
boolean2 = BooleanUtils.toBoolean("', has a length less than 2")
result = oracle_toBoolean(BooleanUtils, "{up")
__record_result__('test16076', 'PASSING', result)

# Test 10383
# --- translated method: test10383 ---
boolean0 = BooleanUtils.toBoolean("!`")
boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
string0 = BooleanUtils.toStringTrueFalse(False)
result = oracle_toBoolean(BooleanUtils, "TL^;")
__record_result__('test10383', 'PASSING', result)

# Test 5765
# --- translated method: test5765 ---
boolean0 = BooleanUtils.toBoolean("-0x")
string0 = BooleanUtils.toStringYesNo(True)
int0 = BooleanUtils.toInteger(False)
boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
string1 = BooleanUtils.toStringTrueFalse(False)
string2 = BooleanUtils.toString(False, "-0x", "False")
result = oracle_toBoolean(BooleanUtils, "ShY}")
__record_result__('test5765', 'PASSING', result)

# Test 10383
# --- translated method: test10383 ---
boolean0 = BooleanUtils.toBoolean("!`")
boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
string0 = BooleanUtils.toStringTrueFalse(False)
result = oracle_toBoolean(BooleanUtils, "TL^;")
__record_result__('test10383', 'PASSING', result)

# Test 5765
# --- translated method: test5765 ---
boolean0 = BooleanUtils.toBoolean("-0x")
string0 = BooleanUtils.toStringYesNo(True)
int0 = BooleanUtils.toInteger(False)
boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
string1 = BooleanUtils.toStringTrueFalse(False)
string2 = BooleanUtils.toString(False, "-0x", "False")
result = oracle_toBoolean(BooleanUtils, "ShY}")
__record_result__('test5765', 'PASSING', result)

# Test 1545
# --- translated method: test1545 ---
boolean0 = True
boolean1 = Boolean(True)
integer0 = Integer(0)
integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0)
int0 = 18
integer2 = Integer(18)
integer3 = Integer(18)
integer4 = Integer(0)
boolean2 = BooleanUtils.toBooleanObject(integer2, integer0, integer3, integer4)
result = oracle_toBoolean(BooleanUtils, "op")
__record_result__('test1545', 'PASSING', result)

# Test 1159
# --- translated method: test1159 ---
boolean0 = Boolean.TRUE
string0 = BooleanUtils.toStringTrueFalse(boolean0)
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test1159', 'PASSING', result)

# Test 204
# --- translated method: test204 ---
boolean0 = Boolean.TRUE
string0 = BooleanUtils.toStringTrueFalse(boolean0)
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test204', 'PASSING', result)

# Test 88
# --- translated method: test88 ---
boolean0 = True
boolean1 = Boolean(True)
integer0 = Integer(0)
integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0)
integer2 = Integer(0)
integer3 = Integer(0)
integer4 = Integer(0)
boolean2 = BooleanUtils.toBooleanObject(integer2, integer0, integer3, integer4)
result = oracle_toBoolean(BooleanUtils, "on")
__record_result__('test88', 'PASSING', result)

# Test 60
# --- translated method: test60 ---
boolean0 = BooleanUtils.toBooleanObject("False")
string0 = BooleanUtils.toStringYesNo(boolean0)
boolean1 = None
string1 = BooleanUtils.toStringTrueFalse(JObject(None, JClass("java.lang.Boolean")))
string2 = "The Integer did not match any specified value"
result = oracle_toBoolean(BooleanUtils, "The Integer did not match any specified value")
__record_result__('test60', 'PASSING', result)

# Test 40
# --- translated method: test40 ---
boolean0 = BooleanUtils.toBoolean("-0x")
result = oracle_toBoolean(BooleanUtils, "-0x")
__record_result__('test40', 'PASSING', result)

# Test 28
# --- translated method: test28 ---
boolean0 = Boolean(True)
integer0 = BooleanUtils.toIntegerObject(boolean0)
boolean1 = BooleanUtils.isNotFalse(boolean0)
boolean2 = BooleanUtils.toBooleanObject("")
boolean3 = BooleanUtils.isFalse(JObject(None, JClass("java.lang.Boolean")))
string0 = BooleanUtils.toStringYesNo(JObject(None, JClass("java.lang.Boolean")))
boolean4 = BooleanUtils.toBooleanObject("@a:Ec44o*qLJI")
booleanArray0 = JArray(JBoolean)(5)
booleanArray0[0] = True
booleanArray0[1] = True
booleanArray0[2] = True
booleanArray0[3] = True
booleanArray0[4] = True
boolean5 = BooleanUtils.xor(booleanArray0)
boolean6 = BooleanUtils.toBooleanDefaultIfNull(JObject(None, JClass("java.lang.Boolean")), True)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean7 = BooleanUtils.toBoolean("")
boolean8 = BooleanUtils.toBooleanObject("@a:Ec44o*qLJI", "@a:Ec44o*qLJI", JObject(None, JClass("java.lang.String")), "Q43]5Psc|")
boolean9 = BooleanUtils.isNotTrue(boolean0)
string2 = BooleanUtils.toString(True, JObject(None, JClass("java.lang.String")), "M.5 Fi4<g!")
string3 = BooleanUtils.toStringOnOff(boolean0)
result = oracle_toBoolean(BooleanUtils, "0x")
__record_result__('test28', 'PASSING', result)

# Test 11104
# --- translated method: test11104 ---
boolean0 = BooleanUtils.toBoolean("`")
boolean1 = BooleanUtils.toBoolean("=?)N+61")
boolean2 = BooleanUtils.toBoolean("=?)N+61")
string0 = BooleanUtils.toStringYesNo(True)
boolean3 = BooleanUtils.toBoolean("O ")
result = oracle_toBoolean(BooleanUtils, "`")
__record_result__('test11104', 'PASSING', result)

# Test 4955
# --- translated method: test4955 ---
boolean0 = BooleanUtils.toBoolean("A blank string is not a valid number")
boolean1 = BooleanUtils.toBooleanObject("A blank string is not a valid number")
string0 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
result = oracle_toBoolean(BooleanUtils, "O[s9")
__record_result__('test4955', 'PASSING', result)

# Test 20634
# --- translated method: test20634 ---
boolean0 = BooleanUtils.toBoolean("To(")
result = oracle_toBoolean(BooleanUtils, "dyFb\"X[#")
__record_result__('test20634', 'PASSING', result)

# Test 17979
# --- translated method: test17979 ---
boolean0 = BooleanUtils.toBoolean("2N")
boolean1 = False
string0 = BooleanUtils.toStringOnOff(True)
result = oracle_toBoolean(BooleanUtils, "on")
__record_result__('test17979', 'PASSING', result)

# Test 17556
# --- translated method: test17556 ---
boolean0 = BooleanUtils.toBoolean("tdY")
boolean1 = BooleanUtils.toBoolean("2N")
string0 = BooleanUtils.toStringOnOff(False)
result = oracle_toBoolean(BooleanUtils, "tdY")
__record_result__('test17556', 'PASSING', result)

# Test 3807
# --- translated method: test3807 ---
string0 = BooleanUtils.toStringTrueFalse(True)
boolean0 = BooleanUtils.toBoolean("True")
booleanUtils0 = BooleanUtils()
result = oracle_toBoolean(BooleanUtils, "Y^ZL")
__record_result__('test3807', 'PASSING', result)

# Test 1169
# --- translated method: test1169 ---
int0 = 290
boolean0 = BooleanUtils.toBooleanObject(JInt(290))
string0 = BooleanUtils.toStringOnOff(False)
boolean1 = BooleanUtils.toBoolean("off")
integer0 = BooleanUtils.toIntegerObject(boolean0)
booleanUtils0 = BooleanUtils()
result = oracle_toBoolean(BooleanUtils, "off")
__record_result__('test1169', 'PASSING', result)

# Test 465
# --- translated method: test465 ---
int0 = 290
boolean0 = BooleanUtils.toBooleanObject(JInt(290))
string0 = BooleanUtils.toStringOnOff(True)
boolean1 = BooleanUtils.toBoolean("on")
integer0 = BooleanUtils.toIntegerObject(boolean0)
booleanUtils0 = BooleanUtils()
result = oracle_toBoolean(BooleanUtils, "on")
__record_result__('test465', 'PASSING', result)

# Test 1999
# --- translated method: test1999 ---
int0 = 0
boolean0 = BooleanUtils.toBooleanObject(0, 0, 0, 0)
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBooleanObject("True")
boolean2 = BooleanUtils.negate(boolean1)
boolean3 = BooleanUtils.toBoolean("True")
string1 = BooleanUtils.toString(False, "True", "The String did not match any specified value")
boolean4 = Boolean.FALSE
result = oracle_toBoolean(BooleanUtils, boolean4)
__record_result__('test1999', 'PASSING', result)

# Test 44
# --- translated method: test44 ---
boolean0 = BooleanUtils.toBoolean("r?ooo#l9lpJr>BP@h0o")
string0 = BooleanUtils.toStringYesNo(False)
boolean1 = Boolean("/Y/)5aSv$n\")qdA#^:S")
result = oracle_toBoolean(BooleanUtils, boolean1)
__record_result__('test44', 'PASSING', result)

# Test 14
# --- translated method: test14 ---
string0 = BooleanUtils.toStringOnOff(False)
boolean0 = BooleanUtils.toBooleanObject(JInt(465))
boolean1 = BooleanUtils.isNotFalse(boolean0)
boolean2 = BooleanUtils.isNotTrue(boolean0)
boolean3 = BooleanUtils.toBoolean("")
boolean4 = BooleanUtils.toBooleanObject(0, 465, 0, 0)
string1 = BooleanUtils.toString(boolean0, "", "off", "")
boolean5 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
result = oracle_toBoolean(BooleanUtils, boolean0)
__record_result__('test14', 'PASSING', result)

# Test 17931
# --- translated method: test17931 ---
boolean0 = BooleanUtils.toBoolean("YPC")
result = oracle_toBoolean(BooleanUtils, "YPC")
__record_result__('test17931', 'PASSING', result)

# Test 19043
# --- translated method: test19043 ---
boolean0 = BooleanUtils.toBoolean("YPC")
boolean1 = BooleanUtils.toBoolean("YPC")
boolean2 = BooleanUtils.toBoolean("+\">r")
booleanArray0 = JArray(JClass("java.lang.Boolean"))(4)
boolean3 = Boolean.valueOf(True)
booleanArray0[0] = boolean3
result = oracle_toBoolean(BooleanUtils, "YPC")
__record_result__('test19043', 'PASSING', result)

# Test 1604
# --- translated method: test1604 ---
boolean0 = BooleanUtils.toBooleanObject((-4020), 0, (-4020), 0)
boolean1 = BooleanUtils.negate(boolean0)
string0 = BooleanUtils.toStringOnOff(boolean1)
boolean2 = BooleanUtils.toBoolean(":")
boolean3 = BooleanUtils.toBoolean("org.apache.commons.lang.BooleanUtils")
string1 = BooleanUtils.toStringTrueFalse(True)
integer0 = Integer(0)
integer1 = BooleanUtils.toIntegerObject(False, integer0, integer0)
integer2 = Integer((-4020))
integer3 = BooleanUtils.toIntegerObject(False, integer0, integer1)
integer4 = Integer((-4020))
integer5 = BooleanUtils.toIntegerObject(False, integer4, integer2)
string2 = BooleanUtils.toStringOnOff(boolean0)
int0 = BooleanUtils.toInteger(False)
booleanUtils0 = BooleanUtils()
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test1604', 'PASSING', result)

# Test 1108
# --- translated method: test1108 ---
boolean0 = BooleanUtils.toBooleanObject((-4020), 0, (-4020), 0)
boolean1 = BooleanUtils.negate(boolean0)
string0 = BooleanUtils.toStringOnOff(boolean1)
boolean2 = BooleanUtils.toBoolean("on")
result = oracle_toBoolean(BooleanUtils, "org.apache.commons.lang.BooleanUtils")
__record_result__('test1108', 'PASSING', result)

# Test 1050
# --- translated method: test1050 ---
string0 = BooleanUtils.toStringTrueFalse(True)
result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test1050', 'PASSING', result)

# Test 992
# --- translated method: test992 ---
boolean0 = True
boolean1 = Boolean.valueOf(True)
result = oracle_toBoolean(BooleanUtils, "TB6h")
__record_result__('test992', 'PASSING', result)

# Test 11339
# --- translated method: test11339 ---
integer0 = Integer(1)
boolean0 = BooleanUtils.toBooleanObject(integer0)
boolean1 = BooleanUtils.toBoolean("u;>")
boolean2 = BooleanUtils.toBoolean("ON2bS")
result = oracle_toBoolean(BooleanUtils, "u;>")
__record_result__('test11339', 'PASSING', result)

# Test 4872
# --- translated method: test4872 ---
boolean0 = BooleanUtils.toBooleanObject(JInt(826))
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, True)
boolean2 = BooleanUtils.toBoolean("True")
boolean3 = BooleanUtils.toBooleanObject(JInt(120))
integer0 = Integer(120)
boolean4 = Boolean(False)
string1 = BooleanUtils.toStringYesNo(boolean4)
boolean5 = BooleanUtils.toBooleanObject(JInt(-450))
boolean6 = BooleanUtils.toBooleanObject(JInt(-450))
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test4872', 'PASSING', result)

# Test 2321
# --- translated method: test2321 ---
boolean0 = BooleanUtils.toBooleanObject(JInt(826))
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, True)
boolean2 = BooleanUtils.toBoolean("True")
boolean3 = BooleanUtils.toBooleanObject(JInt(120))
integer0 = Integer(120)
integer1 = BooleanUtils.toIntegerObject(boolean3, integer0, integer0, integer0)
boolean4 = BooleanUtils.toBooleanObject(120, 120, 120, 839)
boolean5 = BooleanUtils.toBooleanObject(integer0)
boolean6 = BooleanUtils.toBoolean((-900))
result = oracle_toBoolean(BooleanUtils, "w j7w,D0snbTvIGRx3#")
__record_result__('test2321', 'PASSING', result)

# Test 1758
# --- translated method: test1758 ---
boolean0 = BooleanUtils.toBooleanObject(JInt(826))
string0 = BooleanUtils.toStringOnOff(boolean0)
boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, True)
boolean2 = BooleanUtils.toBoolean("on")
boolean3 = BooleanUtils.toBooleanObject(JInt(120))
integer0 = Integer(120)
integer1 = BooleanUtils.toIntegerObject(boolean3, integer0, integer0, integer0)
boolean4 = BooleanUtils.toBooleanObject(120, 120, 120, 839)
boolean5 = BooleanUtils.toBooleanObject(integer0)
boolean6 = BooleanUtils.toBoolean((-900))
result = oracle_toBoolean(BooleanUtils, "w j7w,D0snbTvIGRx3#")
__record_result__('test1758', 'PASSING', result)

# Test 1604
# --- translated method: test1604_dup1 ---
boolean0 = BooleanUtils.toBooleanObject(JInt(826))
string0 = BooleanUtils.toStringYesNo(boolean0)
boolean1 = True
boolean2 = BooleanUtils.toBooleanDefaultIfNull(boolean0, True)
boolean3 = BooleanUtils.toBoolean("yes")
boolean4 = BooleanUtils.toBooleanObject(JInt(120))
integer0 = Integer(120)
integer1 = BooleanUtils.toIntegerObject(boolean4, integer0, integer0, integer0)
boolean5 = BooleanUtils.toBooleanObject(120, 120, 120, 839)
boolean6 = BooleanUtils.toBooleanObject(integer0)
result = oracle_toBoolean(BooleanUtils, "yes")
__record_result__('test1604', 'PASSING', result)

# Test 2
# --- translated method: test2 ---
boolean0 = BooleanUtils.toBoolean(";>")
boolean1 = Boolean(";>")
boolean2 = BooleanUtils.negate(boolean1)
string0 = BooleanUtils.toStringOnOff(False)
boolean3 = True
boolean4 = BooleanUtils.toBooleanObject(True)
int0 = BooleanUtils.toInteger(False, 114, 114)
integer0 = Integer(114)
result = oracle_toBoolean(BooleanUtils, integer0, integer0, integer0)
__record_result__('test2', 'PASSING', result)

# Test 15481
# --- translated method: test15481 ---
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean("L")
boolean2 = BooleanUtils.toBooleanObject("on", "L", "on", "L")
boolean3 = BooleanUtils.isNotTrue(boolean2)
string0 = BooleanUtils.toStringTrueFalse(True)
boolean4 = BooleanUtils.toBoolean("0rg];X.^!sv`")
boolean5 = BooleanUtils.toBoolean("The Integer did not match either specified value")
boolean6 = BooleanUtils.toBoolean("t%FP")
integer0 = Integer(625)
integer1 = Integer.getInteger("The Integer did not match either specified value", integer0)
int0 = 45
integer2 = Integer(678)
integer3 = Integer(45)
boolean7 = BooleanUtils.toBooleanObject(integer3)
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test15481', 'PASSING', result)

# Test 14812
# --- translated method: test14812 ---
string0 = BooleanUtils.toStringTrueFalse(True)
boolean0 = BooleanUtils.toBoolean("ue")
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test14812', 'PASSING', result)

# Test 15740
# --- translated method: test15740 ---
boolean0 = BooleanUtils.toBoolean("r4yew")
boolean1 = Boolean.valueOf("r4yew")
boolean2 = BooleanUtils.toBoolean("w7t")
boolean3 = BooleanUtils.toBoolean("TxuBq68(p~")
boolean4 = BooleanUtils.toBoolean("c")
boolean5 = BooleanUtils.toBoolean("w7t")
string0 = BooleanUtils.toString(False, "t3#", "c")
result = oracle_toBoolean(BooleanUtils, "yes")
__record_result__('test15740', 'PASSING', result)

# Test 16095
# --- translated method: test16095 ---
string0 = "on"
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean("jbM7u;[~Q ;M")
boolean2 = BooleanUtils.toBoolean("Tff")
result = oracle_toBoolean(BooleanUtils, "tfa")
__record_result__('test16095', 'PASSING', result)

# Test 13453
# --- translated method: test13453 ---
boolean0 = BooleanUtils.toBoolean("jbM7u;[~Q ;M")
boolean1 = BooleanUtils.toBoolean("off")
result = oracle_toBoolean(BooleanUtils, "t3#")
__record_result__('test13453', 'PASSING', result)

# Test 12579
# --- translated method: test12579 ---
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean("jbM7u;[~Q ;M")
boolean2 = BooleanUtils.toBoolean("Tff")
result = oracle_toBoolean(BooleanUtils, "tfa")
__record_result__('test12579', 'PASSING', result)

# Test 16159
# --- translated method: test16159 ---
boolean0 = BooleanUtils.toBoolean("jbM7u;[~Q ;M")
boolean1 = BooleanUtils.toBoolean("off")
string0 = "Y]-c"
result = oracle_toBoolean(BooleanUtils, "t3#")
__record_result__('test16159', 'PASSING', result)

# Test 16086
# --- translated method: test16086 ---
boolean0 = BooleanUtils.toBoolean("jbM7u;[~Q ;M")
boolean1 = BooleanUtils.toBoolean("of")
result = oracle_toBoolean(BooleanUtils, "t3#")
__record_result__('test16086', 'PASSING', result)

# Test 13861
# --- translated method: test13861 ---
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean("L")
boolean2 = BooleanUtils.toBooleanObject("on", "L", "on", "L")
boolean3 = BooleanUtils.isNotTrue(boolean2)
string0 = BooleanUtils.toStringTrueFalse(True)
boolean4 = BooleanUtils.toBoolean("0rg];X.^!sv`")
boolean5 = BooleanUtils.toBoolean("The Integer did not match either specified value")
boolean6 = BooleanUtils.toBoolean("t%FP")
integer0 = Integer(102)
integer1 = Integer(625)
integer2 = Integer.getInteger("The Integer did not match either specified value", integer1)
int0 = 45
integer3 = Integer(678)
integer4 = Integer(45)
boolean7 = BooleanUtils.toBooleanObject(integer4)
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test13861', 'PASSING', result)

# Test 11934
# --- translated method: test11934 ---
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean("jbM7u;[~Q ;M")
boolean2 = BooleanUtils.toBoolean("Tff")
boolean3 = BooleanUtils.toBooleanObject(JInt(117))
result = oracle_toBoolean(BooleanUtils, "off")
__record_result__('test11934', 'PASSING', result)

# Test 9076
# --- translated method: test9076 ---
boolean0 = Boolean("yn")
boolean1 = BooleanUtils.toBooleanObject(JInt(117))
boolean2 = BooleanUtils.negate(boolean1)
boolean3 = BooleanUtils.isFalse(boolean2)
result = oracle_toBoolean(BooleanUtils, "OL")
__record_result__('test9076', 'PASSING', result)

# Test 7705
# --- translated method: test7705 ---
string0 = "on"
boolean0 = BooleanUtils.toBoolean("on")
int0 = 117
boolean1 = BooleanUtils.toBooleanObject(JInt(117))
boolean2 = BooleanUtils.negate(boolean1)
boolean3 = BooleanUtils.isNotTrue(boolean2)
string1 = "OL"
result = oracle_toBoolean(BooleanUtils, "OL")
__record_result__('test7705', 'PASSING', result)

# Test 5099
# --- translated method: test5099 ---
boolean0 = BooleanUtils.toBoolean((-233))
boolean1 = BooleanUtils.toBooleanObject("")
boolean2 = BooleanUtils.isFalse(JObject(None, JClass("java.lang.Boolean")))
boolean3 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
boolean4 = BooleanUtils.isTrue(JObject(None, JClass("java.lang.Boolean")))
boolean5 = BooleanUtils.toBoolean("")
boolean6 = Boolean.valueOf(JObject(None, JClass("java.lang.String")))
boolean7 = BooleanUtils.isFalse(boolean6)
boolean8 = BooleanUtils.toBoolean("-0x")
boolean9 = Boolean.valueOf("Array element ")
boolean10 = BooleanUtils.isFalse(boolean6)
boolean11 = BooleanUtils.toBoolean("-0x")
boolean12 = Boolean.valueOf("Array element ")
boolean13 = BooleanUtils.toBoolean("<pv`O,")
result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test5099', 'PASSING', result)

# Test 2612
# --- translated method: test2612 ---
boolean0 = BooleanUtils.toBoolean("yes")
string0 = "The String did not match either specified value"
result = oracle_toBoolean(BooleanUtils, "%x,v/}]h")
__record_result__('test2612', 'PASSING', result)

# Test 1166
# --- translated method: test1166 ---
int0 = 1159
boolean0 = BooleanUtils.toBooleanObject(0, 102, 0, 1159)
booleanUtils0 = BooleanUtils()
boolean1 = BooleanUtils.toBoolean("i1", "i1", "<]2?@p7TSIg>")
result = oracle_toBoolean(BooleanUtils, "i1")
__record_result__('test1166', 'PASSING', result)

# Test 8
# --- translated method: test8 ---
int0 = 1159
boolean0 = BooleanUtils.toBooleanObject(0, 102, 0, 1159)
booleanUtils0 = BooleanUtils()
boolean1 = BooleanUtils.toBoolean("i1", "i1", "<]2?@p7TSIg>")
result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test8', 'PASSING', result)

# Test 6
# --- translated method: test6 ---
booleanUtils0 = BooleanUtils()
result = oracle_toBoolean(BooleanUtils, "~/ LpSwzo7")
__record_result__('test6', 'PASSING', result)

# Test 12198
# --- translated method: test12198 ---
boolean0 = True
string0 = BooleanUtils.toStringYesNo(True)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
result = oracle_toBoolean(BooleanUtils, " /")
__record_result__('test12198', 'PASSING', result)

# Test 11447
# --- translated method: test11447 ---
string0 = BooleanUtils.toStringYesNo(True)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean0 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
result = oracle_toBoolean(BooleanUtils, " /")
__record_result__('test11447', 'PASSING', result)

# Test 3347
# --- translated method: test3347 ---
boolean0 = Boolean("")
boolean1 = BooleanUtils.isFalse(boolean0)
integer0 = Integer(3)
integer1 = Integer.getInteger("", 3)
integer2 = BooleanUtils.toIntegerObject(boolean0, integer0, integer1, integer0)
boolean2 = BooleanUtils.toBoolean(663)
int0 = BooleanUtils.toInteger(True)
booleanArray0 = JArray(JBoolean)(8)
booleanArray0[0] = True
booleanArray0[1] = True
booleanArray0[2] = True
booleanArray0[3] = True
booleanArray0[4] = True
booleanArray0[5] = True
booleanArray0[6] = True
booleanArray0[7] = True
boolean3 = BooleanUtils.xor(booleanArray0)
boolean4 = BooleanUtils.toBoolean("")
boolean5 = Boolean.TRUE
string0 = BooleanUtils.toStringTrueFalse(boolean5)
string1 = BooleanUtils.toStringYesNo(True)
string2 = ""
boolean6 = Boolean.valueOf("bjVt")
result = oracle_toBoolean(BooleanUtils, "bjVt")
__record_result__('test3347', 'PASSING', result)

# Test 38
# --- translated method: test38_dup1 ---
boolean0 = False
string0 = BooleanUtils.toStringOnOff(False)
boolean1 = BooleanUtils.toBooleanObject(JInt(120))
integer0 = Integer(0)
integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0)
integer2 = Integer.getInteger("off")
integer3 = BooleanUtils.toIntegerObject(boolean1, JObject(None, JClass("java.lang.Integer")), integer1, JObject(None, JClass("java.lang.Integer")))
boolean2 = BooleanUtils.toBooleanObject(integer1)
booleanUtils0 = BooleanUtils()
booleanArray0 = JArray(JBoolean)(9)
booleanArray0[0] = False
booleanArray0[1] = False
booleanArray0[2] = False
booleanArray0[3] = False
booleanArray0[4] = False
booleanArray0[5] = False
booleanArray0[6] = False
booleanArray0[7] = False
booleanArray0[8] = False
boolean3 = BooleanUtils.xor(booleanArray0)
integer4 = Integer(0)
integer5 = Integer(0)
integer6 = Integer.getInteger("y*?Dyi@F*eWj", integer1)
boolean4 = BooleanUtils.toBoolean(integer4, integer5, integer6)
result = oracle_toBoolean(BooleanUtils, "off")
__record_result__('test38', 'PASSING', result)

# Test 20307
# --- translated method: test20307 ---
result = oracle_toBoolean(BooleanUtils, "sf")
__record_result__('test20307', 'PASSING', result)

# Test 12560
# --- translated method: test12560 ---
boolean0 = BooleanUtils.toBoolean("oR")
result = oracle_toBoolean(BooleanUtils, "0x")
__record_result__('test12560', 'PASSING', result)

# Test 3707
# --- translated method: test3707 ---
string0 = "True"
result = oracle_toBoolean(BooleanUtils, "on")
__record_result__('test3707', 'PASSING', result)

# Test 1763
# --- translated method: test1763 ---
boolean0 = BooleanUtils.toBooleanObject(True)
boolean1 = BooleanUtils.toBooleanObject(JInt(568))
boolean2 = BooleanUtils.toBoolean(boolean1)
string0 = "True"
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test1763', 'PASSING', result)

# Test 15706
# --- translated method: test15706 ---
boolean0 = Boolean("0>x")
boolean1 = BooleanUtils.toBoolean("T&<")
result = oracle_toBoolean(BooleanUtils, "0>x")
__record_result__('test15706', 'PASSING', result)

# Test 7834
# --- translated method: test7834 ---
result = oracle_toBoolean(BooleanUtils, "v.Q")
__record_result__('test7834', 'PASSING', result)

# Test 2194
# --- translated method: test2194 ---
int0 = BooleanUtils.toInteger(True)
boolean0 = BooleanUtils.toBoolean("")
boolean1 = BooleanUtils.toBooleanObject(JInt(893))
string0 = "-0x"
string1 = BooleanUtils.toString(boolean1, "", "{}", "-0x")
int1 = 0
boolean2 = BooleanUtils.toBooleanObject(JInt(0))
boolean3 = BooleanUtils.negate(boolean2)
boolean4 = BooleanUtils.negate(boolean2)
result = oracle_toBoolean(BooleanUtils, "-0x")
__record_result__('test2194', 'PASSING', result)

# Test 749
# --- translated method: test749 ---
string0 = "*-"
result = oracle_toBoolean(BooleanUtils, "*-")
__record_result__('test749', 'PASSING', result)

# Test 3959
# --- translated method: test3959 ---
boolean0 = False
int0 = BooleanUtils.toInteger(False)
int1 = BooleanUtils.toInteger(False)
string0 = BooleanUtils.toStringOnOff(False)
boolean1 = BooleanUtils.toBoolean("TMS<")
booleanArray0 = JArray(JBoolean)(5)
booleanArray0[0] = False
booleanArray0[1] = False
booleanArray0[2] = False
booleanArray0[3] = False
booleanArray0[4] = False
boolean2 = BooleanUtils.xor(booleanArray0)
integer0 = Integer(116)
boolean3 = Boolean(True)
boolean4 = BooleanUtils.isTrue(JObject(False, JClass("java.lang.Boolean")))
result = oracle_toBoolean(BooleanUtils, "off")
__record_result__('test3959', 'PASSING', result)

# Test 32
# --- translated method: test32 ---
string0 = BooleanUtils.toStringOnOff(False)
boolean0 = BooleanUtils.toBoolean("off")
result = oracle_toBoolean(BooleanUtils, 1759)
__record_result__('test32', 'PASSING', result)

# Test 6339
# --- translated method: test6339 ---
boolean0 = BooleanUtils.toBoolean("3Y")
boolean1 = BooleanUtils.toBooleanObject(", Length: 0")
integer0 = Integer((-2525))
integer1 = Integer((-113))
boolean2 = BooleanUtils.toBooleanObject(integer1)
integer2 = Integer.getInteger(", Length: ")
string0 = BooleanUtils.toStringYesNo(True)
result = oracle_toBoolean(BooleanUtils, "yes")
__record_result__('test6339', 'PASSING', result)

# Test 6862
# --- translated method: test6862 ---
boolean0 = BooleanUtils.toBoolean("off")
booleanUtils0 = BooleanUtils()
result = oracle_toBoolean(BooleanUtils, "{}")
__record_result__('test6862', 'PASSING', result)

# Test 8238
# --- translated method: test8238 ---
boolean0 = BooleanUtils.toBoolean("off")
booleanUtils0 = BooleanUtils()
result = oracle_toBoolean(BooleanUtils, "{}")
__record_result__('test8238', 'PASSING', result)

# Test 4052
# --- translated method: test4052 ---
result = oracle_toBoolean(BooleanUtils, "oN!f")
__record_result__('test4052', 'PASSING', result)

# Test 2372
# --- translated method: test2372 ---
string0 = BooleanUtils.toStringOnOff(True)
boolean0 = BooleanUtils.toBooleanObject("on")
string1 = BooleanUtils.toStringYesNo(boolean0)
string2 = BooleanUtils.toStringTrueFalse(True)
boolean1 = BooleanUtils.toBoolean("on")
boolean2 = BooleanUtils.toBooleanObject(102, 102, 0, 0)
integer0 = Integer(1241)
boolean3 = BooleanUtils.toBooleanObject(False)
boolean4 = BooleanUtils.toBoolean("True", "True", "Array cannot be empty.")
booleanUtils0 = BooleanUtils()
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test2372', 'PASSING', result)

# Test 651
# --- translated method: test651 ---
string0 = "ff"
result = oracle_toBoolean(BooleanUtils, "ff")
__record_result__('test651', 'PASSING', result)

# Test 5
# --- translated method: test5 ---
string0 = BooleanUtils.toStringOnOff(True)
boolean0 = BooleanUtils.toBooleanObject("on")
string1 = BooleanUtils.toStringYesNo(boolean0)
string2 = BooleanUtils.toStringTrueFalse(True)
boolean1 = BooleanUtils.toBoolean("on")
boolean2 = BooleanUtils.toBooleanObject(102, 102, 0, 0)
integer0 = Integer(1241)
integer1 = Integer(0)
boolean3 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer1)
boolean4 = BooleanUtils.isFalse(boolean3)
string3 = BooleanUtils.toStringYesNo(boolean2)
result = oracle_toBoolean(BooleanUtils, boolean2)
__record_result__('test5', 'PASSING', result)

# Test 14519
# --- translated method: test14519 ---
boolean0 = Boolean.FALSE
string0 = BooleanUtils.toStringOnOff(boolean0)
result = oracle_toBoolean(BooleanUtils, "O@")
__record_result__('test14519', 'PASSING', result)

# Test 2055
# --- translated method: test2055 ---
int0 = BooleanUtils.toInteger(True, 0, (-135))
boolean0 = BooleanUtils.toBooleanObject(True)
string0 = BooleanUtils.toStringTrueFalse(True)
integer0 = Integer((-357))
boolean1 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer0)
boolean2 = BooleanUtils.toBoolean("True")
boolean3 = BooleanUtils.toBoolean("]Hv'ek")
string1 = BooleanUtils.toStringYesNo(True)
integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, JObject(None, JClass("java.lang.Integer")))
string2 = BooleanUtils.toStringOnOff(True)
boolean4 = BooleanUtils.isNotTrue(boolean1)
boolean5 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")), integer0)
boolean6 = Boolean(True)
boolean7 = Boolean.FALSE
integer2 = BooleanUtils.toIntegerObject(boolean7)
boolean8 = BooleanUtils.toBooleanObject(0, 0, 0, 0)
result = oracle_toBoolean(BooleanUtils, "on")
__record_result__('test2055', 'PASSING', result)

# Test 45
# --- translated method: test45 ---
boolean0 = None
string0 = BooleanUtils.toStringTrueFalse(JObject(None, JClass("java.lang.Boolean")))
int0 = 978
boolean1 = BooleanUtils.toBoolean(978)
boolean2 = BooleanUtils.toBooleanObject(1250, 1250, 1250, 0)
string1 = BooleanUtils.toStringOnOff(boolean2)
result = oracle_toBoolean(BooleanUtils, "<Qo")
__record_result__('test45', 'PASSING', result)

# Test 45
# --- translated method: test45 ---
boolean0 = None
string0 = BooleanUtils.toStringTrueFalse(JObject(None, JClass("java.lang.Boolean")))
int0 = 978
boolean1 = BooleanUtils.toBoolean(978)
boolean2 = BooleanUtils.toBooleanObject(1250, 1250, 1250, 0)
string1 = BooleanUtils.toStringOnOff(boolean2)
result = oracle_toBoolean(BooleanUtils, "<Qo")
__record_result__('test45', 'PASSING', result)

# Test 15366
# --- translated method: test15366 ---
string0 = "n"
result = oracle_toBoolean(BooleanUtils, "n")
__record_result__('test15366', 'PASSING', result)

# Test 14520
# --- translated method: test14520 ---
result = oracle_toBoolean(BooleanUtils, "n")
__record_result__('test14520', 'PASSING', result)

# Test 3741
# --- translated method: test3741 ---
boolean0 = BooleanUtils.toBoolean("E-")
boolean1 = BooleanUtils.toBooleanObject(JInt(95))
boolean2 = BooleanUtils.toBooleanObject(JInt(95))
string0 = BooleanUtils.toStringOnOff(False)
result = oracle_toBoolean(BooleanUtils, "O")
__record_result__('test3741', 'PASSING', result)

# Test 19
# --- translated method: test19 ---
result = oracle_toBoolean(BooleanUtils, "on")
__record_result__('test19', 'PASSING', result)

# Test 5284
# --- translated method: test5284 ---
string0 = BooleanUtils.toStringTrueFalse(True)
int0 = Integer((-2099))
boolean0 = BooleanUtils.toBoolean("True")
boolean1 = BooleanUtils.toBoolean(2638, 2638, (-1745))
booleanUtils0 = BooleanUtils()
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test5284', 'PASSING', result)

# Test 9
# --- translated method: test9 ---
string0 = BooleanUtils.toStringTrueFalse(False)
integer0 = Integer(114)
integer1 = BooleanUtils.toIntegerObject(True, integer0, JObject(None, JClass("java.lang.Integer")))
boolean0 = BooleanUtils.toBooleanObject(integer1)
boolean1 = BooleanUtils.isNotTrue(boolean0)
int0 = BooleanUtils.toInteger(False, 2638, (-2099))
boolean2 = BooleanUtils.toBoolean("False")
boolean3 = BooleanUtils.toBooleanDefaultIfNull(boolean0, False)
result = oracle_toBoolean(BooleanUtils, 2638, 2638, (-1745))
__record_result__('test9', 'PASSING', result)

# Test 1423
# --- translated method: test1423 ---
boolean0 = True
boolean1 = Boolean.valueOf(True)
boolean2 = BooleanUtils.toBooleanDefaultIfNull(boolean1, False)
integer0 = Integer((-702))
string0 = BooleanUtils.toStringOnOff(True)
string1 = BooleanUtils.toStringTrueFalse(True)
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test1423', 'PASSING', result)

# Test 1155
# --- translated method: test1155 ---
boolean0 = Boolean.valueOf(True)
boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, False)
boolean2 = BooleanUtils.toBooleanObject(False)
string0 = BooleanUtils.toStringYesNo(boolean0)
integer0 = Integer((-2116))
integer1 = Integer.getInteger("m^T|XK%Gs`)[-p%", (-2116))
boolean3 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer1)
boolean4 = BooleanUtils.isNotTrue(boolean3)
boolean5 = BooleanUtils.toBooleanObject(False)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean6 = BooleanUtils.toBoolean("yes")
result = oracle_toBoolean(BooleanUtils, (-2116))
__record_result__('test1155', 'PASSING', result)

# Test 155
# --- translated method: test155 ---
boolean0 = BooleanUtils.toBoolean(803)
boolean1 = BooleanUtils.toBooleanObject("[%|1Cr_cjS")
integer0 = Integer(548)
integer1 = BooleanUtils.toIntegerObject(True)
integer2 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")), integer0, integer1, integer0)
string0 = BooleanUtils.toStringOnOff(True)
string1 = BooleanUtils.toStringTrueFalse(True)
result = oracle_toBoolean(BooleanUtils, "on")
__record_result__('test155', 'PASSING', result)

# Test 10934
# --- translated method: test10934 ---
boolean0 = BooleanUtils.toBoolean("}]H")
boolean1 = BooleanUtils.toBoolean("U-n")
int0 = 65
result = oracle_toBoolean(BooleanUtils, (-2961), 78, (-2961))
__record_result__('test10934', 'PASSING', result)

# Test 10524
# --- translated method: test10524 ---
int0 = 88
boolean0 = BooleanUtils.toBoolean("The String did not match any specified value")
integer0 = Integer(88)
boolean1 = BooleanUtils.toBoolean("p98FpG:07%,6J&")
boolean2 = BooleanUtils.toBoolean("U-n")
int1 = 65
result = oracle_toBoolean(BooleanUtils, 88, 88, 65)
__record_result__('test10524', 'PASSING', result)

# Test 11364
# --- translated method: test11364 ---
boolean0 = Boolean("no")
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBoolean("Q&")
integer0 = Integer((-3084))
boolean2 = BooleanUtils.toBoolean(";t|")
string1 = "F\\K`4MeG"
boolean3 = BooleanUtils.toBoolean("FK`4MeG")
boolean4 = BooleanUtils.toBoolean("on")
result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")))
__record_result__('test11364', 'PASSING', result)

# Test 10834
# --- translated method: test10834 ---
string0 = BooleanUtils.toStringOnOff(True)
string1 = ">tBU"
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean("True")
boolean2 = Boolean("on")
result = oracle_toBoolean(BooleanUtils, " is not a valid number.")
__record_result__('test10834', 'PASSING', result)

# Test 7213
# --- translated method: test7213 ---
string0 = BooleanUtils.toStringTrueFalse(True)
boolean0 = BooleanUtils.toBoolean("n")
string1 = "#E/+"
boolean1 = BooleanUtils.toBoolean("#E/+")
boolean2 = Boolean("#E/+")
result = oracle_toBoolean(BooleanUtils, "True")
__record_result__('test7213', 'PASSING', result)

# Test 101
# --- translated method: test101 ---
string0 = BooleanUtils.toStringYesNo(True)
result = oracle_toBoolean(BooleanUtils, "yes")
__record_result__('test101', 'PASSING', result)

# Test 1215
# --- translated method: test1215 ---
boolean0 = False
string0 = BooleanUtils.toString(False, "&IW", "&IW")
string1 = BooleanUtils.toStringOnOff(False)
boolean1 = Boolean.valueOf("off")
integer0 = BooleanUtils.toIntegerObject(False)
string2 = BooleanUtils.toString(False, "/XVN{oG", "J4Oml$<*Qiu;` v")
boolean2 = BooleanUtils.toBoolean("&IW")
booleanArray0 = JArray(JClass("java.lang.Boolean"))(2)
booleanArray0[1] = boolean1
result = oracle_toBoolean(BooleanUtils, (-2464))
__record_result__('test1215', 'PASSING', result)

# Test 15272
# --- translated method: test15272 ---
result = oracle_toBoolean(BooleanUtils, "oZ")
__record_result__('test15272', 'PASSING', result)

# Test 11864
# --- translated method: test11864 ---
int0 = BooleanUtils.toInteger(False)
boolean0 = Boolean.valueOf("Y~e")
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBoolean("Y~e")
boolean2 = True
string1 = BooleanUtils.toStringOnOff(True)
result = oracle_toBoolean(BooleanUtils, "on")
__record_result__('test11864', 'PASSING', result)

# Test 5744
# --- translated method: test5744 ---
boolean0 = BooleanUtils.toBoolean("E")
boolean1 = BooleanUtils.toBooleanObject("E")
boolean2 = Boolean("E")
result = oracle_toBoolean(BooleanUtils, "yes")
__record_result__('test5744', 'PASSING', result)

# Test 325
# --- translated method: test325 ---
integer0 = BooleanUtils.toIntegerObject(True)
boolean0 = False
string0 = BooleanUtils.toStringOnOff(False)
result = oracle_toBoolean(BooleanUtils, "off")
__record_result__('test325', 'PASSING', result)

# Test 49
# --- translated method: test49 ---
integer0 = BooleanUtils.toIntegerObject(False)
integer1 = BooleanUtils.toIntegerObject(False, integer0, integer0)
integer2 = Integer(0)
integer3 = Integer((-719))
boolean0 = BooleanUtils.toBooleanObject(integer1, integer2, integer0, integer3)
boolean1 = BooleanUtils.toBooleanObject(True)
integer4 = BooleanUtils.toIntegerObject(True)
boolean2 = BooleanUtils.toBoolean(boolean0)
string0 = BooleanUtils.toStringTrueFalse(True)
boolean3 = BooleanUtils.toBoolean("True")
boolean4 = Boolean.valueOf(True)
string1 = BooleanUtils.toStringYesNo(boolean4)
result = oracle_toBoolean(BooleanUtils, "True", "True", "")
__record_result__('test49', 'PASSING', result)

# Test 7
# --- translated method: test7 ---
integer0 = BooleanUtils.toIntegerObject(True)
boolean0 = True
string0 = BooleanUtils.toStringOnOff(True)
result = oracle_toBoolean(BooleanUtils, "on")
__record_result__('test7', 'PASSING', result)
