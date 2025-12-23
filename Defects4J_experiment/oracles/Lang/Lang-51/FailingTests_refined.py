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
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass  # needed to call the Java method

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.StringIndexOutOfBoundsException": "thrown due to improper string length handling",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
    # *** Manual Post Processing
    return JClass("org.apache.commons.lang.BooleanUtils").toBoolean(args[0] if len(args) > 0 else None)


def oracle_toBoolean(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''

    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # size_before = receiver_or_class.size()  # example

    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "java.lang.StringIndexOutOfBoundsException" and len(args[0]) == 3:
        #     return "FAILING", "bug-signature exception for input of length 3", {"exception": et, "args": args}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check for specific input cases that should return false but may not due to the bug
    if args and isinstance(args[0], str):
        input_str = args[0]
        if len(input_str) == 3 and input_str.lower() == "tru":
            return "FAILING", "Input 'tru' should return false but does not", {"ret": str(ret), "args": args}

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; absence of exceptions and correct return values imply expected behavior.

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}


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
# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_51\FailingTests.java

# from java.io import File
# from java.lang import Boolean
# from java.lang import Byte
# from java.lang import Character
# from java.lang import Comparable
# from java.lang import Double
# from java.lang import Float
# from java.lang import Integer
# from java.lang import Long
# from java.lang import Math
# from java.lang import Number
# from java.lang import Object
# from java.lang import Short
# from java.lang import String
# from java.lang import System
# from java.net import URL
# from java.text import DateFormat
# from java.text import SimpleDateFormat
# from java.time import Clock
# from java.time import Instant
# from java.time import LocalDate
# from java.time import ZoneId
# from java.time import ZonedDateTime
# from java.time.chrono import HijrahDate
# from java.time.chrono import MinguoDate
# from java.util import ArrayList
# from java.util import Calendar
# from java.util import Collection
# from java.util import Collections
# from java.util import Date
# from java.util import GregorianCalendar
# from java.util import HashMap
# from java.util import HashSet
# from java.util import LinkedList
# from java.util import List
# from java.util import Map
# from java.util import Random
# from java.util import Set
# from java.util import SimpleTimeZone
# from java.util import Stack
# from java.util import TimeZone
# 
# from org.jfree.data.time import Day
# from org.jfree.data.time import FixedMillisecond
# from org.jfree.data.time import Hour
# from org.jfree.data.time import Millisecond
# from org.jfree.data.time import Minute
# from org.jfree.data.time import Month
# from org.jfree.data.time import Second
# from org.jfree.data.time import SerialDate
# from org.jfree.data.time import SimpleTimePeriod
# from org.jfree.data.time import SpreadsheetDate
# from org.jfree.data.time import TimeSeries
# from org.jfree.data.time import TimeSeriesDataItem
# from org.jfree.data.time import Week
# from org.jfree.data.time import Year
# from org.jfree.data.xy import CategoryTableXYDataset
# from org.jfree.data.xy import DefaultTableXYDataset
# from org.jfree.data.xy import DefaultXYDataset
# from org.jfree.data.xy import OHLCDataItem
# from org.jfree.data.xy import XYDataItem
# from org.jfree.data.xy import XYDatasetTableModel
# from org.jfree.data.xy import XYSeries
# from org.junit import After
# from org.junit import Before
# from org.junit import Test
# from org.junit.runner import RunWith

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

# Test 11661
# --- translated method: test11661 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_toBoolean(BooleanUtils, "Tru")
__record_result__('test11661', 'FAILING', result)

# Test 11661
# --- translated method: test11661 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_toBoolean(BooleanUtils, "abc")
__record_result__('test1', 'FAILING', result)

# Test 11661
# --- translated method: test11661 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_toBoolean(BooleanUtils, "123")
__record_result__('test2', 'FAILING', result)

# Test 11661
# --- translated method: test11661 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_toBoolean(BooleanUtils, "???")
__record_result__('test3', 'FAILING', result)



# # Test 19777
# # --- translated method: test19777 ---
# boolean0 = BooleanUtils.toBooleanObject("")
# string0 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# string1 = "The Integer did not match either specified value"
# boolean1 = BooleanUtils.toBoolean(">|[8iyRe eAZv")
# boolean2 = BooleanUtils.toBooleanObject(Integer.MAX_VALUE)
# boolean3 = BooleanUtils.isNotTrue(boolean2)
# boolean4 = BooleanUtils.toBoolean("True")
# int0 = 0
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, (-1224), 110, 110)
# __record_result__('test19777', 'FAILING', result)
#
# # Test 12372
# # --- translated method: test12372 ---
# boolean0 = BooleanUtils.toBoolean("tre")
# boolean1 = Boolean.FALSE
# boolean2 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean3 = BooleanUtils.isTrue(boolean1)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "tre", ")wtQRg~PE?r=*%", "Index: ")
# __record_result__('test12372', 'FAILING', result)
#
# # Test 2455
# # --- translated method: test2455 ---
# string0 = None
# boolean0 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean1 = BooleanUtils.toBooleanObject("")
# string1 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# string2 = "The Integer did not match either specified value"
# boolean2 = BooleanUtils.toBoolean(">|[8iyRe eAZv")
# boolean3 = BooleanUtils.toBooleanObject(Integer.MAX_VALUE)
# boolean4 = BooleanUtils.isNotTrue(boolean3)
# boolean5 = BooleanUtils.toBoolean("True")
# int0 = 0
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, (-1224), 110, 110)
# __record_result__('test2455', 'FAILING', result)
#
# # Test 811
# # --- translated method: test811 ---
# boolean0 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean1 = BooleanUtils.toBooleanObject("")
# string0 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# string1 = "The Integer did not match either specified value"
# boolean2 = BooleanUtils.toBoolean("The Integer did not match either specified value")
# boolean3 = BooleanUtils.isNotTrue(JObject(None, JClass("java.lang.Boolean")))
# boolean4 = BooleanUtils.toBoolean("")
# boolean5 = BooleanUtils.toBoolean((-1224), 0, (-1224))
# booleanUtils0 = BooleanUtils()
# boolean6 = BooleanUtils.toBoolean("{}")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, (-1224), 0, 3272)
# __record_result__('test811', 'FAILING', result)
#
# # Test 56
# # --- translated method: test56 ---
# string0 = None
# boolean0 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean1 = BooleanUtils.toBooleanObject("")
# string1 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# string2 = "The Integer did not match either specified value"
# boolean2 = BooleanUtils.toBoolean("The Integer did not match either specified value")
# boolean3 = BooleanUtils.isNotTrue(JObject(None, JClass("java.lang.Boolean")))
# string3 = ""
# boolean4 = BooleanUtils.toBoolean("")
# boolean5 = BooleanUtils.toBoolean((-1224), 0, (-1224))
# booleanUtils0 = BooleanUtils()
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, (-1224), 0, 3272)
# __record_result__('test56', 'FAILING', result)
#
# # Test 38
# # --- translated method: test38 ---
# booleanArray0 = JArray(JBoolean)(1)
# booleanArray0[0] = False
# boolean0 = BooleanUtils.xor(booleanArray0)
# string0 = BooleanUtils.toStringOnOff(False)
# string1 = BooleanUtils.toStringOnOff(True)
# boolean1 = BooleanUtils.toBoolean("J1u!")
# integer0 = BooleanUtils.toIntegerObject(JObject(False, JClass("java.lang.Boolean")))
# string2 = ""
# boolean2 = BooleanUtils.toBooleanObject("on", "off", "on", "")
# string3 = ""
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "off", "J1u!", "")
# __record_result__('test38', 'FAILING', result)
#
# # Test 30
# # --- translated method: test30 ---
# boolean0 = BooleanUtils.toBoolean("defects4j.instrumentation.enabled")
# booleanArray0 = JArray(JBoolean)(7)
# booleanArray0[0] = False
# booleanArray0[1] = False
# booleanArray0[2] = True
# booleanArray0[3] = False
# booleanArray0[4] = True
# booleanArray0[5] = False
# booleanArray0[6] = False
# boolean1 = BooleanUtils.xor(booleanArray0)
# boolean2 = BooleanUtils.isNotFalse(JObject(True, JClass("java.lang.Boolean")))
# integer0 = BooleanUtils.toIntegerObject(True)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "defects4j.instrumentation.enabled", "The String did not match any specified value", "")
# __record_result__('test30', 'FAILING', result)
#
# # Test 24125
# # --- translated method: test24125 ---
# boolean0 = BooleanUtils.toBoolean("tQue")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 14, 2279, 111)
# __record_result__('test24125', 'FAILING', result)
#
# # Test 3405
# # --- translated method: test3405 ---
# boolean0 = BooleanUtils.toBoolean("nK")
# string0 = BooleanUtils.toStringOnOff(True)
# boolean1 = Boolean.valueOf(False)
# int0 = BooleanUtils.toInteger(boolean1, 570, 570, (-2272))
# boolean2 = BooleanUtils.toBoolean("7N")
# boolean3 = BooleanUtils.toBoolean("7N")
# integer0 = Integer((-2272))
# integer1 = Integer((-2272))
# integer2 = Integer((-108))
# integer3 = BooleanUtils.toIntegerObject(boolean1, integer1, integer2, integer1)
# integer4 = Integer((-2272))
# integer5 = Integer(3271)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer3, integer4, integer5)
# __record_result__('test3405', 'FAILING', result)
#
# # Test 352
# # --- translated method: test352 ---
# boolean0 = BooleanUtils.toBooleanObject("kp$An':S:5b")
# boolean1 = BooleanUtils.toBoolean("nK")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "lU'T", " is not a valid number.", " is not a valid number.")
# __record_result__('test352', 'FAILING', result)
#
# # Test 6427
# # --- translated method: test6427 ---
# string0 = BooleanUtils.toStringTrueFalse(False)
# boolean0 = BooleanUtils.toBoolean("O?(")
# boolean1 = BooleanUtils.toBoolean("tTlU")
# int0 = 2847
# integer0 = Integer(2847)
# int1 = BooleanUtils.toInteger(False)
# boolean2 = BooleanUtils.toBoolean("-0x")
# boolean3 = BooleanUtils.toBooleanObject("tTlU")
# boolean4 = BooleanUtils.toBooleanObject("{}")
# boolean5 = BooleanUtils.negate(JObject(None, JClass("java.lang.Boolean")))
# integer1 = Integer(0)
# integer2 = Integer(0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.Integer")), integer2, integer2)
# __record_result__('test6427', 'FAILING', result)
#
# # Test 12292
# # --- translated method: test12292 ---
# boolean0 = BooleanUtils.toBoolean(";>")
# boolean1 = BooleanUtils.toBoolean(";>")
# boolean2 = BooleanUtils.toBooleanObject(";>")
# string0 = BooleanUtils.toString(JObject(None, JClass("java.lang.Boolean")), ";>", JObject(None, JClass("java.lang.String")), "_,su!(V>&\"iU")
# boolean3 = BooleanUtils.toBoolean("_,su!(V>&\"iU")
# boolean4 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
# integer0 = Integer(1486)
# boolean5 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer0)
# string1 = BooleanUtils.toStringOnOff(boolean5)
# boolean6 = BooleanUtils.toBoolean("on")
# boolean7 = BooleanUtils.toBoolean(";>")
# boolean8 = BooleanUtils.toBoolean(1486)
# integer1 = Integer(2)
# integer2 = Integer(987)
# integer3 = Integer(2)
# integer4 = Integer(2)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer2, integer3, integer4)
# __record_result__('test12292', 'FAILING', result)
#
# # Test 12348
# # --- translated method: test12348 ---
# integer0 = Integer.getInteger("!|fRI-~WW)SYC!i")
# integer1 = Integer.getInteger("WC8", 84)
# boolean0 = BooleanUtils.toBoolean("!|fRI-~WW)SYC!i")
# int0 = BooleanUtils.toInteger(False, 84, 84)
# boolean1 = Boolean.TRUE
# boolean2 = BooleanUtils.toBooleanObject(JInt(84))
# boolean3 = BooleanUtils.isFalse(boolean2)
# string0 = BooleanUtils.toStringOnOff(False)
# boolean4 = BooleanUtils.toBoolean("WC8")
# boolean5 = BooleanUtils.toBoolean("True")
# string1 = BooleanUtils.toStringOnOff(False)
# boolean6 = BooleanUtils.toBoolean("8`")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "$@&\"sOkJ", "Ozc[[<bH2vJK){}Y}B", "off")
# __record_result__('test12348', 'FAILING', result)
#
# # Test 12020
# # --- translated method: test12020 ---
# boolean0 = BooleanUtils.toBoolean("PD")
# integer0 = BooleanUtils.toIntegerObject(False)
# boolean1 = BooleanUtils.toBoolean("A blank string is not a valid number")
# int0 = 120
# boolean2 = BooleanUtils.toBooleanObject(JInt(120))
# integer1 = Integer(120)
# boolean3 = Boolean(True)
# string0 = BooleanUtils.toStringYesNo(boolean3)
# boolean4 = BooleanUtils.toBooleanObject(JInt(-1153))
# string1 = "`8<\\Tz"
# boolean5 = BooleanUtils.toBoolean("`8<Tz")
# string2 = BooleanUtils.toString(True, "yes", "PD")
# boolean6 = BooleanUtils.toBooleanObject(JInt(-1155))
# boolean7 = BooleanUtils.toBoolean("a blank string is not a valid number")
# boolean8 = Boolean("yes")
# boolean9 = BooleanUtils.toBoolean("yes")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "`8<Tz", "A blank string is not a valid number", "yes")
# __record_result__('test12020', 'FAILING', result)
#
# # Test 586
# # --- translated method: test586 ---
# boolean0 = BooleanUtils.toBoolean("8FY,xR<lSp&7]U")
# boolean1 = BooleanUtils.toBoolean("+=?$")
# int0 = (-929)
# integer0 = Integer((-929))
# boolean2 = BooleanUtils.toBooleanObject(integer0)
# boolean3 = BooleanUtils.isTrue(boolean2)
# booleanUtils0 = BooleanUtils()
# boolean4 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 3, (-2042), (-2042))
# __record_result__('test586', 'FAILING', result)
#
# # Test 2858
# # --- translated method: test2858 ---
# boolean0 = BooleanUtils.toBoolean((-233))
# boolean1 = BooleanUtils.toBooleanObject("")
# boolean2 = BooleanUtils.isFalse(JObject(None, JClass("java.lang.Boolean")))
# boolean3 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
# boolean4 = BooleanUtils.isTrue(JObject(None, JClass("java.lang.Boolean")))
# boolean5 = BooleanUtils.toBoolean("i975]=nZ15q17t]")
# boolean6 = Boolean.valueOf(JObject(None, JClass("java.lang.String")))
# boolean7 = BooleanUtils.isFalse(boolean6)
# boolean8 = BooleanUtils.toBoolean("-0x")
# boolean9 = Boolean.valueOf("1b$e%TlgpCje5W4|EY")
# int0 = (-233)
# integer0 = Integer((-233))
# integer1 = Integer.getInteger("i975]=nZ15q17t]")
# integer2 = Integer((-1281))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer2, integer0, integer0)
# __record_result__('test2858', 'FAILING', result)
#
# # # Test 1258
# # # --- translated method: test1258 ---
# # boolean0 = BooleanUtils.toBoolean((-233))
# # boolean1 = BooleanUtils.toBooleanObject("")
# # boolean2 = BooleanUtils.isFalse(JObject(None, JClass("java.lang.Boolean")))
# # boolean3 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
# # boolean4 = BooleanUtils.isTrue(JObject(None, JClass("java.lang.Boolean")))
# # boolean5 = BooleanUtils.toBoolean("O-Y0DchSqbF", "O-Y0DchSqbF", "R{Es{")
# # string0 = "xUXD"
# # result = oracle_toBoolean(BooleanUtils, "xUXD")
# # __record_result__('test1258', 'FAILING', result)
# # integer0 = Integer(0)
# # integer1 = Integer(0)
# # integer2 = Integer(579)
# # # Declared exception: java.lang.NumberFormatException
# # # For input string: \"w^.Why'eHN;qK4tRaR\"
# # Integer.valueOf("w^.Why'eHN;qK4tRaR")
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # # Test 1166
# # # --- translated method: test1166 ---
# # int0 = 1159
# # boolean0 = BooleanUtils.toBooleanObject(0, 102, 0, 1159)
# # booleanUtils0 = BooleanUtils()
# # boolean1 = BooleanUtils.toBoolean("i1", "i1", "<]2?@p7TSIg>")
# # result = oracle_toBoolean(BooleanUtils, "i1")
# # __record_result__('test1166', 'FAILING', result)
# # integer0 = Integer(117)
# # # Undeclared exception: java.lang.NullPointerException
# # # no message in exception (getMessage() returned null)
# # Integer.decode(JObject(None, JClass("java.lang.String")))
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # # Test 8
# # # --- translated method: test8 ---
# # int0 = 1159
# # boolean0 = BooleanUtils.toBooleanObject(0, 102, 0, 1159)
# # booleanUtils0 = BooleanUtils()
# # boolean1 = BooleanUtils.toBoolean("i1", "i1", "<]2?@p7TSIg>")
# # result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")))
# # __record_result__('test8', 'FAILING', result)
# # integer0 = Integer(117)
# # integer1 = Integer(2196)
# # # Undeclared exception: java.lang.NullPointerException
# # # no message in exception (getMessage() returned null)
# # Integer.decode(JObject(None, JClass("java.lang.String")))
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # # Test 6
# # # --- translated method: test6 ---
# # booleanUtils0 = BooleanUtils()
# # result = oracle_toBoolean(BooleanUtils, "~/ LpSwzo7")
# # __record_result__('test6', 'FAILING', result)
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The Integer did not match any specified value
# # BooleanUtils.toBooleanObject(1291, 116, 116, 116)
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 2
# # --- translated method: test2 ---
# integer0 = BooleanUtils.toIntegerObject(False)
# boolean0 = Boolean.FALSE
# boolean1 = BooleanUtils.isNotTrue(boolean0)
# int0 = 574
# boolean2 = BooleanUtils.toBoolean(0, 0, 574)
# boolean3 = Boolean.TRUE
# boolean4 = BooleanUtils.isFalse(boolean3)
# string0 = BooleanUtils.toStringOnOff(True)
# string1 = BooleanUtils.toStringTrueFalse(False)
# string2 = BooleanUtils.toString(False, "!.1wKFDTuC", "!.1wKFDTuC")
# string3 = BooleanUtils.toStringTrueFalse(False)
# boolean5 = BooleanUtils.toBoolean(">#}f\"&zKw6UF5")
# boolean6 = BooleanUtils.toBooleanObject(True)
# boolean7 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
# boolean8 = BooleanUtils.isTrue(boolean0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 574, 0, 0)
# __record_result__('test2', 'FAILING', result)
#
# # Test 2
# # --- translated method: test2_dup1 ---
# integer0 = BooleanUtils.toIntegerObject(False)
# boolean0 = Boolean.FALSE
# boolean1 = BooleanUtils.isNotTrue(boolean0)
# int0 = 574
# boolean2 = BooleanUtils.toBoolean(0, 0, 574)
# boolean3 = Boolean.TRUE
# boolean4 = BooleanUtils.isFalse(boolean3)
# string0 = BooleanUtils.toStringOnOff(True)
# string1 = BooleanUtils.toStringTrueFalse(False)
# string2 = BooleanUtils.toString(False, "!.1wKFDTuC", "!.1wKFDTuC")
# string3 = BooleanUtils.toStringTrueFalse(False)
# boolean5 = BooleanUtils.toBoolean(">#}f\"&zKw6UF5")
# boolean6 = BooleanUtils.toBooleanObject(True)
# boolean7 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
# boolean8 = BooleanUtils.isTrue(boolean0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 574, 0, 0)
# __record_result__('test2', 'FAILING', result)
#
# # Test 90
# # --- translated method: test90 ---
# boolean0 = None
# boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.Boolean")))
# boolean2 = BooleanUtils.toBoolean("on")
# string0 = BooleanUtils.toStringOnOff(False)
# integer0 = Integer((-549))
# integer1 = Integer((-585))
# integer2 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")), integer0, integer1, integer1)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "k`xi`EcMECeIx9", "1#<=V{ir'7*Vn2q-nD", "")
# __record_result__('test90', 'FAILING', result)
#
# # # Test 38
# # # --- translated method: test38 ---
# # boolean0 = False
# # string0 = BooleanUtils.toStringOnOff(False)
# # boolean1 = BooleanUtils.toBooleanObject(120)
# # integer0 = Integer(0)
# # integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0)
# # integer2 = Integer.getInteger("off")
# # integer3 = BooleanUtils.toIntegerObject(boolean1, JObject(None, JClass("java.lang.Integer")), integer1, JObject(None, JClass("java.lang.Integer")))
# # boolean2 = BooleanUtils.toBooleanObject(integer1)
# # booleanUtils0 = BooleanUtils()
# # booleanArray0 = JArray(JBoolean)(9)
# # booleanArray0[0] = False
# # booleanArray0[1] = False
# # booleanArray0[2] = False
# # booleanArray0[3] = False
# # booleanArray0[4] = False
# # booleanArray0[5] = False
# # booleanArray0[6] = False
# # booleanArray0[7] = False
# # booleanArray0[8] = False
# # boolean3 = BooleanUtils.xor(booleanArray0)
# # integer4 = Integer(0)
# # integer5 = Integer(0)
# # integer6 = Integer.getInteger("y*?Dyi@F*eWj", integer1)
# # boolean4 = BooleanUtils.toBoolean(integer4, integer5, integer6)
# # result = oracle_toBoolean(BooleanUtils, "off")
# # __record_result__('test38', 'FAILING', result)
# # string1 = BooleanUtils.toStringTrueFalse(False)
# # boolean6 = BooleanUtils.toBoolean("v^}C 1uTM3|OS4==W")
# # booleanArray1 = JArray(JClass("java.lang.Boolean"))(0)
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # Array is empty
# # BooleanUtils.xor(booleanArray1)
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 8
# # --- translated method: test8_dup1 ---
# string0 = BooleanUtils.toStringTrueFalse(False)
# boolean0 = BooleanUtils.toBoolean(83, 83, 83)
# boolean1 = Boolean("")
# string1 = BooleanUtils.toString(boolean1, "off", "yes", "r5+IFJL4Fm")
# string2 = BooleanUtils.toString(False, "", "False")
# string3 = BooleanUtils.toStringYesNo(boolean1)
# int0 = BooleanUtils.toInteger(True, 4433, 83)
# int1 = BooleanUtils.toInteger(False)
# boolean2 = BooleanUtils.toBoolean("The Array must not be None")
# integer0 = BooleanUtils.toIntegerObject(True)
# string4 = BooleanUtils.toStringYesNo(False)
# integer1 = Integer(1234)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer1, integer0, integer0)
# __record_result__('test8', 'FAILING', result)
#
# # Test 4
# # --- translated method: test4 ---
# integer0 = Integer((-612))
# integer1 = Integer((-612))
# integer2 = Integer((-1417))
# integer3 = BooleanUtils.toIntegerObject(True, integer2, integer1)
# boolean0 = BooleanUtils.toBoolean(integer0, integer1, integer3)
# boolean1 = BooleanUtils.toBooleanObject(integer1)
# boolean2 = BooleanUtils.negate(boolean1)
# int0 = BooleanUtils.toInteger(True)
# boolean3 = BooleanUtils.toBoolean("")
# string0 = BooleanUtils.toString(boolean1, "S`m", "S`m", "")
# booleanArray0 = JArray(JBoolean)(4)
# booleanArray0[0] = True
# booleanArray0[1] = True
# booleanArray0[2] = True
# booleanArray0[3] = True
# boolean4 = BooleanUtils.xor(booleanArray0)
# integer4 = BooleanUtils.toIntegerObject(True)
# boolean5 = BooleanUtils.toBoolean("")
# string1 = BooleanUtils.toStringYesNo(boolean1)
# integer5 = Integer((-1417))
# boolean6 = BooleanUtils.toBooleanObject(integer5)
# boolean7 = BooleanUtils.toBooleanObject("")
# string2 = BooleanUtils.toStringYesNo(JObject(None, JClass("java.lang.Boolean")))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "AYu|I~", "|s", "-@erhp:gC")
# __record_result__('test4', 'FAILING', result)
#
# # Test 17843
# # --- translated method: test17843 ---
# boolean0 = BooleanUtils.toBoolean("uN")
# boolean1 = BooleanUtils.toBoolean("Gu&+-~E;")
# integer0 = Integer(924)
# integer1 = Integer(3251)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.Integer")), integer0, integer1)
# __record_result__('test17843', 'FAILING', result)
#
# # Test 1171
# # --- translated method: test1171 ---
# integer0 = Integer(533)
# boolean0 = BooleanUtils.toBooleanObject(integer0)
# integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0)
# booleanUtils0 = BooleanUtils()
# booleanArray0 = JArray(JBoolean)(3)
# booleanArray0[0] = False
# booleanArray0[1] = True
# booleanArray0[2] = False
# boolean1 = BooleanUtils.xor(booleanArray0)
# boolean2 = BooleanUtils.toBoolean("PxfT")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, (-348), (-3446), 89)
# __record_result__('test1171', 'FAILING', result)
#
# # Test 3380
# # --- translated method: test3380 ---
# int0 = BooleanUtils.toInteger(True)
# boolean0 = BooleanUtils.toBoolean("")
# int1 = 893
# boolean1 = BooleanUtils.toBooleanObject(JInt(893))
# string0 = "On/>"
# boolean2 = BooleanUtils.toBoolean("On/>")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "On/>", "W7HMAoEOPhc", ")")
# __record_result__('test3380', 'FAILING', result)
#
# # Test 16
# # --- translated method: test16 ---
# boolean0 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean1 = BooleanUtils.negate(JObject(None, JClass("java.lang.Boolean")))
# int0 = BooleanUtils.toInteger(False, 70, 70)
# boolean2 = BooleanUtils.toBooleanObject(JInt(-962))
# int1 = BooleanUtils.toInteger(JObject(None, JClass("java.lang.Boolean")), 953, (-962), 70)
# integer0 = Integer(953)
# boolean3 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer0)
# string0 = None
# string1 = BooleanUtils.toString(False, JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
# boolean4 = BooleanUtils.toBooleanObject(JInt(68))
# string2 = BooleanUtils.toStringOnOff(boolean4)
# integer1 = Integer(68)
# integer2 = Integer(0)
# integer3 = BooleanUtils.toIntegerObject(False, integer1, integer2)
# string3 = BooleanUtils.toStringOnOff(False)
# boolean5 = BooleanUtils.toBoolean("")
# boolean6 = BooleanUtils.toBoolean(3439, 854, 3439)
# string4 = BooleanUtils.toStringYesNo(True)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 953, 3439, 0)
# __record_result__('test16', 'FAILING', result)
#
# # Test 17984
# # --- translated method: test17984 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test17984', 'FAILING', result)
#
# # Test 82
# # --- translated method: test82 ---
# boolean0 = BooleanUtils.toBoolean("IeFW")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "IeFW", "|wVv~K3U}F|?XJFp>Tc", "")
# __record_result__('test82', 'FAILING', result)
#
# # Test 60
# # --- translated method: test60_dup1 ---
# boolean0 = Boolean.valueOf(True)
# integer0 = BooleanUtils.toIntegerObject(boolean0)
# boolean1 = BooleanUtils.toBooleanObject(integer0)
# boolean2 = BooleanUtils.toBoolean(boolean1)
# boolean3 = BooleanUtils.toBoolean("no")
# integer1 = BooleanUtils.toIntegerObject(boolean1)
# integer2 = Integer(1662)
# integer3 = Integer(69)
# integer4 = BooleanUtils.toIntegerObject(False, integer2, integer3)
# boolean4 = BooleanUtils.toBooleanObject(integer4)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 1662, 0, 69)
# __record_result__('test60', 'FAILING', result)
#
# # # Test 20
# # # --- translated method: test20 ---
# # integer0 = BooleanUtils.toIntegerObject(False)
# # string0 = BooleanUtils.toStringOnOff(False)
# # boolean0 = BooleanUtils.toBoolean(1234)
# # boolean1 = BooleanUtils.toBooleanObject("off")
# # boolean2 = BooleanUtils.isFalse(boolean1)
# # result = oracle_toBoolean(BooleanUtils, "off")
# # __record_result__('test20', 'FAILING', result)
# # int0 = BooleanUtils.toInteger(boolean1, 1234, 1315, 1315)
# # boolean4 = BooleanUtils.toBooleanObject("}b{>?hA*{Ln;%+.jb")
# # integer1 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")))
# # int1 = BooleanUtils.toInteger(True)
# # booleanArray0 = JArray(JClass("java.lang.Boolean"))(6)
# # booleanArray0[0] = boolean1
# # booleanArray0[1] = None
# # booleanArray0[2] = boolean1
# # booleanArray0[3] = boolean1
# # booleanArray0[4] = None
# # booleanArray0[5] = boolean1
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The array must not contain any null elements
# # BooleanUtils.xor(booleanArray0)
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 10
# # --- translated method: test10 ---
# int0 = BooleanUtils.toInteger(True)
# boolean0 = BooleanUtils.toBooleanObject(False)
# boolean1 = BooleanUtils.negate(boolean0)
# boolean2 = BooleanUtils.negate(boolean1)
# integer0 = BooleanUtils.toIntegerObject(boolean2)
# boolean3 = BooleanUtils.toBooleanObject(integer0)
# boolean4 = BooleanUtils.toBooleanObject("")
# boolean5 = BooleanUtils.toBoolean("", "", "")
# boolean6 = BooleanUtils.isFalse(boolean3)
# boolean7 = BooleanUtils.toBoolean(" C%rf=O")
# boolean8 = BooleanUtils.isNotFalse(boolean1)
# boolean9 = BooleanUtils.toBooleanObject(True)
# boolean10 = BooleanUtils.toBoolean(0)
# string0 = BooleanUtils.toStringYesNo(False)
# boolean11 = BooleanUtils.toBooleanObject(JInt(1))
# boolean12 = BooleanUtils.toBooleanObject(JInt(46))
# boolean13 = Boolean(False)
# boolean14 = BooleanUtils.toBoolean(boolean13)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "", JObject(None, JClass("java.lang.String")), "The array must not contain any None elements")
# __record_result__('test10', 'FAILING', result)
#
# # Test 2
# # --- translated method: test2 ---
# booleanArray0 = JArray(JBoolean)(8)
# booleanArray0[0] = False
# booleanArray0[1] = True
# booleanArray0[2] = True
# booleanArray0[3] = True
# booleanArray0[4] = False
# booleanArray0[5] = False
# booleanArray0[6] = True
# booleanArray0[7] = True
# boolean0 = BooleanUtils.xor(booleanArray0)
# string0 = BooleanUtils.toString(True, JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
# boolean1 = BooleanUtils.toBoolean(115, 115, 78)
# integer0 = Integer(10)
# boolean2 = BooleanUtils.toBoolean(integer0, JObject(None, JClass("java.lang.Integer")), integer0)
# boolean3 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# string1 = BooleanUtils.toString(True, JObject(None, JClass("java.lang.String")), "")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "f\"~", "}P", JObject(None, JClass("java.lang.String")))
# __record_result__('test2', 'FAILING', result)
#
# # Test 10
# # --- translated method: test10 ---
# int0 = BooleanUtils.toInteger(True)
# boolean0 = BooleanUtils.toBooleanObject(False)
# boolean1 = BooleanUtils.negate(boolean0)
# boolean2 = BooleanUtils.negate(boolean1)
# integer0 = BooleanUtils.toIntegerObject(boolean2)
# boolean3 = BooleanUtils.toBooleanObject(integer0)
# boolean4 = BooleanUtils.toBooleanObject("")
# boolean5 = BooleanUtils.toBoolean("", "", "")
# boolean6 = BooleanUtils.isFalse(boolean3)
# boolean7 = BooleanUtils.toBoolean(" C%rf=O")
# boolean8 = BooleanUtils.isNotFalse(boolean1)
# boolean9 = BooleanUtils.toBooleanObject(True)
# boolean10 = BooleanUtils.toBoolean(0)
# string0 = BooleanUtils.toStringYesNo(False)
# boolean11 = BooleanUtils.toBooleanObject(JInt(1))
# boolean12 = BooleanUtils.toBooleanObject(JInt(46))
# boolean13 = Boolean(False)
# boolean14 = BooleanUtils.toBoolean(boolean13)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "", JObject(None, JClass("java.lang.String")), "The array must not contain any None elements")
# __record_result__('test10', 'FAILING', result)
#
# # Test 2
# # --- translated method: test2_dup2 ---
# booleanArray0 = JArray(JBoolean)(8)
# booleanArray0[0] = False
# booleanArray0[1] = True
# booleanArray0[2] = True
# booleanArray0[3] = True
# booleanArray0[4] = False
# booleanArray0[5] = False
# booleanArray0[6] = True
# booleanArray0[7] = True
# boolean0 = BooleanUtils.xor(booleanArray0)
# string0 = BooleanUtils.toString(True, JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
# boolean1 = BooleanUtils.toBoolean(115, 115, 78)
# integer0 = Integer(10)
# boolean2 = BooleanUtils.toBoolean(integer0, JObject(None, JClass("java.lang.Integer")), integer0)
# boolean3 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# string1 = BooleanUtils.toString(True, JObject(None, JClass("java.lang.String")), "")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "f\"~", "}P", JObject(None, JClass("java.lang.String")))
# __record_result__('test2', 'FAILING', result)
#
# # Test 11661
# # --- translated method: test11661 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test11661', 'FAILING', result)
#
# # Test 1138
# # --- translated method: test1138 ---
# integer0 = Integer(0)
# boolean0 = BooleanUtils.toBooleanObject(integer0)
# integer1 = Integer(4239)
# integer2 = Integer(0)
# boolean1 = BooleanUtils.toBoolean(integer0, integer1, integer2)
# boolean2 = BooleanUtils.toBooleanObject(integer2, integer2, integer2, integer0)
# string0 = BooleanUtils.toStringYesNo(True)
# boolean3 = BooleanUtils.toBoolean("yes")
# integer3 = BooleanUtils.toIntegerObject(True)
# boolean4 = BooleanUtils.toBoolean(2286)
# integer4 = Integer(4239)
# boolean5 = BooleanUtils.toBooleanObject(True)
# integer5 = BooleanUtils.toIntegerObject(boolean5, integer4, integer0, integer0)
# boolean6 = BooleanUtils.toBooleanObject("")
# boolean7 = BooleanUtils.toBooleanObject(JInt(0))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 1117, 102, 5)
# __record_result__('test1138', 'FAILING', result)
#
# # Test 13
# # --- translated method: test13 ---
# boolean0 = BooleanUtils.toBooleanObject(JInt(0))
# boolean1 = BooleanUtils.isNotFalse(boolean0)
# int0 = BooleanUtils.toInteger(True, 0, 0)
# boolean2 = BooleanUtils.isFalse(boolean0)
# string0 = "`6KR0#aEqN8\"[ "
# string1 = BooleanUtils.toString(True, "`6KR0#aEqN8\"[ ", "`6KR0#aEqN8\"[ ")
# boolean3 = True
# integer0 = BooleanUtils.toIntegerObject(True)
# boolean4 = BooleanUtils.toBoolean(", '")
# boolean5 = True
# integer1 = BooleanUtils.toIntegerObject(True)
# int1 = (-867)
# boolean6 = BooleanUtils.toBoolean((-867))
# integer2 = Integer(0)
# integer3 = BooleanUtils.toIntegerObject(boolean0, integer2, integer0, integer1)
# boolean7 = BooleanUtils.toBooleanObject("`6KR0#aEqN8\"[ ")
# boolean8 = BooleanUtils.toBooleanObject(JInt(0))
# int2 = 1448
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 1448, 0, 0)
# __record_result__('test13', 'FAILING', result)
#
# # Test 11
# # --- translated method: test11 ---
# boolean0 = Boolean(False)
# int0 = BooleanUtils.toInteger(boolean0, 116, 116, 509)
# boolean1 = BooleanUtils.toBoolean("off")
# string0 = BooleanUtils.toStringOnOff(boolean0)
# boolean2 = BooleanUtils.toBoolean(116)
# integer0 = Integer(116)
# integer1 = Integer(116)
# boolean3 = BooleanUtils.toBooleanObject(integer0, integer1, integer0, integer0)
# booleanUtils0 = BooleanUtils()
# boolean4 = BooleanUtils.toBoolean("False")
# boolean5 = BooleanUtils.toBoolean("off", "off", "iYVV_pdIS:Ib&!yWH")
# int1 = 0
# boolean6 = BooleanUtils.toBoolean(0, 2051, 0)
# integer2 = Integer(509)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer1, JObject(None, JClass("java.lang.Integer")), integer2)
# __record_result__('test11', 'FAILING', result)
#
# # Test 14281
# # --- translated method: test14281 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test14281', 'FAILING', result)
#
# # Test 14829
# # --- translated method: test14829 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test14829', 'FAILING', result)
#
# # Test 10194
# # --- translated method: test10194 ---
# booleanArray0 = JArray(JBoolean)(17)
# booleanArray0[0] = True
# booleanArray0[14] = True
# boolean0 = BooleanUtils.xor(booleanArray0)
# string0 = "otf"
# boolean1 = BooleanUtils.toBoolean("otf")
# integer0 = Integer(115)
# boolean2 = BooleanUtils.toBooleanObject(";M URtO%qGU}t")
# boolean3 = BooleanUtils.toBoolean(599)
# boolean4 = BooleanUtils.toBoolean("False")
# boolean5 = BooleanUtils.toBooleanObject("False")
# boolean6 = BooleanUtils.toBoolean("+K")
# boolean7 = Boolean("False")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 599, 16, 3378)
# __record_result__('test10194', 'FAILING', result)
#
# # Test 7400
# # --- translated method: test7400 ---
# booleanArray0 = JArray(JBoolean)(2)
# booleanArray0[0] = True
# booleanArray0[1] = True
# boolean0 = BooleanUtils.xor(booleanArray0)
# boolean1 = BooleanUtils.toBoolean("otf")
# integer0 = Integer(115)
# boolean2 = BooleanUtils.toBooleanObject(";M URtO%qGU}t")
# boolean3 = BooleanUtils.toBoolean(599)
# boolean4 = BooleanUtils.toBoolean("False")
# boolean5 = BooleanUtils.toBooleanObject("False")
# boolean6 = BooleanUtils.toBoolean("+K")
# boolean7 = Boolean("False")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 599, 16, 3378)
# __record_result__('test7400', 'FAILING', result)
#
# # Test 10476
# # --- translated method: test10476 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test10476', 'FAILING', result)
#
# # Test 25
# # --- translated method: test25 ---
# string0 = None
# boolean0 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean1 = BooleanUtils.toBooleanObject(False)
# boolean2 = BooleanUtils.negate(boolean1)
# string1 = BooleanUtils.toStringOnOff(False)
# boolean3 = BooleanUtils.toBooleanObject(False)
# integer0 = Integer(0)
# integer1 = Integer(1777)
# boolean4 = BooleanUtils.toBoolean(integer0, integer0, integer1)
# integer2 = Integer(0)
# integer3 = BooleanUtils.toIntegerObject(boolean3, integer0, integer2, integer2)
# int0 = 68
# int1 = BooleanUtils.toInteger(False, (-1), 68)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 68, (-1), 3363)
# __record_result__('test25', 'FAILING', result)
#
# # Test 12955
# # --- translated method: test12955 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test12955', 'FAILING', result)
#
# # Test 10890
# # --- translated method: test10890 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test10890', 'FAILING', result)
#
# # Test 2948
# # --- translated method: test2948 ---
# string0 = BooleanUtils.toStringYesNo(True)
# integer0 = Integer(115)
# integer1 = Integer(115)
# integer2 = Integer(115)
# boolean0 = BooleanUtils.toBooleanObject(integer1, integer2, JObject(None, JClass("java.lang.Integer")), integer2)
# boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# string1 = BooleanUtils.toStringTrueFalse(boolean0)
# boolean2 = BooleanUtils.toBoolean("--")
# boolean3 = BooleanUtils.toBoolean("o<")
# boolean4 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "--", "(sM7wcUG*85hu@$fm", "(sM7wcUG*85hu@$fm")
# __record_result__('test2948', 'FAILING', result)
#
# # Test 2415
# # --- translated method: test2415 ---
# boolean0 = BooleanUtils.toBoolean(0)
# boolean1 = BooleanUtils.toBoolean("!!d:N:5,mvyV%wm")
# boolean2 = BooleanUtils.toBoolean("!!d:N:5,mvyV%wm")
# string0 = BooleanUtils.toStringOnOff(False)
# boolean3 = BooleanUtils.toBooleanObject(JInt(0))
# boolean4 = BooleanUtils.toBoolean("--")
# booleanArray0 = JArray(JClass("java.lang.Boolean"))(2)
# booleanArray0[0] = boolean3
# booleanArray0[1] = boolean3
# boolean5 = BooleanUtils.xor(booleanArray0)
# string1 = BooleanUtils.toStringTrueFalse(boolean5)
# boolean6 = BooleanUtils.toBoolean("!!d:N:5,mvyV%wm")
# boolean7 = BooleanUtils.toBoolean("#E/+")
# boolean8 = BooleanUtils.toBoolean("False")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "False", "The String did not match either specified value", "--")
# __record_result__('test2415', 'FAILING', result)
#
# # Test 2268
# # --- translated method: test2268 ---
# string0 = BooleanUtils.toStringTrueFalse(True)
# boolean0 = BooleanUtils.toBoolean("-n")
# boolean1 = BooleanUtils.toBoolean("#E/+")
# boolean2 = BooleanUtils.toBoolean("True")
# boolean3 = BooleanUtils.toBoolean("True")
# integer0 = Integer(3118)
# boolean4 = Boolean("-n")
# string1 = BooleanUtils.toStringOnOff(boolean4)
# integer1 = BooleanUtils.toIntegerObject(False)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "sEv+W*TJ3q!%1Z6A", "#E/+", "True")
# __record_result__('test2268', 'FAILING', result)
#
# # Test 2190
# # --- translated method: test2190 ---
# boolean0 = BooleanUtils.toBoolean("on")
# string0 = BooleanUtils.toStringTrueFalse(False)
# string1 = BooleanUtils.toStringOnOff(True)
# boolean1 = BooleanUtils.toBooleanObject(JInt(-2033))
# integer0 = BooleanUtils.toIntegerObject(True)
# integer1 = BooleanUtils.toIntegerObject(True)
# boolean2 = None
# boolean3 = BooleanUtils.isTrue(JObject(None, JClass("java.lang.Boolean")))
# boolean4 = BooleanUtils.toBoolean("on")
# boolean5 = BooleanUtils.toBooleanObject("on")
# int0 = 1
# int1 = (-2713)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 1, (-2713), (-2713))
# __record_result__('test2190', 'FAILING', result)
#
# # Test 1178
# # --- translated method: test1178 ---
# string0 = BooleanUtils.toStringTrueFalse(True)
# integer0 = None
# integer1 = Integer(115)
# boolean0 = BooleanUtils.toBooleanObject(JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")), integer1)
# string1 = "--"
# boolean1 = BooleanUtils.toBoolean("--")
# string2 = BooleanUtils.toStringTrueFalse(True)
# boolean2 = BooleanUtils.toBoolean("#E/+")
# boolean3 = BooleanUtils.toBoolean("True")
# boolean4 = BooleanUtils.toBoolean("True")
# string3 = "3"
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")), "The String did not match either specified value", "T|TJc<#iH$_E@")
# __record_result__('test1178', 'FAILING', result)
#
# # Test 828
# # --- translated method: test828 ---
# boolean0 = BooleanUtils.toBoolean(0)
# string0 = "!!d:N:5,mvyV%wm"
# boolean1 = BooleanUtils.toBoolean("!!d:N:5,mvyV%wm")
# string1 = BooleanUtils.toStringTrueFalse(False)
# boolean2 = BooleanUtils.toBoolean("!!d:N:5,mvyV%wm")
# string2 = BooleanUtils.toStringOnOff(False)
# boolean3 = BooleanUtils.toBooleanObject(JInt(0))
# integer0 = BooleanUtils.toIntegerObject(False)
# integer1 = BooleanUtils.toIntegerObject(True)
# boolean4 = BooleanUtils.isTrue(JObject(None, JClass("java.lang.Boolean")))
# boolean5 = BooleanUtils.toBoolean("off")
# boolean6 = BooleanUtils.toBooleanObject("False")
# boolean7 = BooleanUtils.toBoolean(0, (-453), 0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, (-453), 0, 0)
# __record_result__('test828', 'FAILING', result)
#
# # Test 752
# # --- translated method: test752 ---
# int0 = BooleanUtils.toInteger(True, 0, (-1357))
# boolean0 = BooleanUtils.toBooleanObject(True)
# boolean1 = BooleanUtils.isFalse(boolean0)
# boolean2 = Boolean.TRUE
# integer0 = BooleanUtils.toIntegerObject(boolean2)
# string0 = BooleanUtils.toStringYesNo(True)
# string1 = BooleanUtils.toStringYesNo(boolean2)
# boolean3 = BooleanUtils.toBooleanObject(JObject(None, JClass("java.lang.String")))
# integer1 = Integer((-1357))
# boolean4 = BooleanUtils.toBooleanObject(integer0, integer0, integer1, integer1)
# boolean5 = Boolean.valueOf(False)
# boolean6 = BooleanUtils.toBooleanDefaultIfNull(boolean5, True)
# boolean7 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean8 = BooleanUtils.toBoolean("yes")
# boolean9 = BooleanUtils.toBoolean("yes")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "3", JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
# __record_result__('test752', 'FAILING', result)
#
# # Test 534
# # --- translated method: test534 ---
# string0 = BooleanUtils.toString(True, JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
# integer0 = Integer(115)
# boolean0 = BooleanUtils.toBooleanObject(JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")), integer0)
# boolean1 = BooleanUtils.toBoolean("--")
# string1 = BooleanUtils.toStringTrueFalse(True)
# boolean2 = BooleanUtils.isTrue(JObject(None, JClass("java.lang.Boolean")))
# boolean3 = BooleanUtils.toBoolean("--")
# boolean4 = BooleanUtils.toBooleanObject("^-(v%")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 1007, (-1073741822), 3879)
# __record_result__('test534', 'FAILING', result)
#
# # Test 53
# # --- translated method: test53 ---
# int0 = 0
# int1 = BooleanUtils.toInteger(True, 0, (-1357))
# boolean0 = BooleanUtils.toBooleanObject(True)
# boolean1 = BooleanUtils.isFalse(boolean0)
# boolean2 = Boolean.TRUE
# integer0 = BooleanUtils.toIntegerObject(boolean2)
# string0 = BooleanUtils.toStringYesNo(True)
# string1 = BooleanUtils.toStringYesNo(boolean2)
# boolean3 = BooleanUtils.toBooleanObject(JObject(None, JClass("java.lang.String")))
# integer1 = Integer((-1357))
# boolean4 = BooleanUtils.toBooleanObject(integer0, integer0, integer1, integer1)
# boolean5 = Boolean.valueOf(False)
# boolean6 = BooleanUtils.toBooleanDefaultIfNull(boolean5, True)
# boolean7 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean8 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean9 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "3", JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
# __record_result__('test53', 'FAILING', result)
#
# # Test 16074
# # --- translated method: test16074 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test16074', 'FAILING', result)
#
# # Test 1397
# # --- translated method: test1397 ---
# int0 = BooleanUtils.toInteger(False, 0, 0)
# string0 = "yes"
# boolean0 = BooleanUtils.toBoolean("yes")
# boolean1 = Boolean.valueOf(False)
# boolean2 = BooleanUtils.negate(boolean1)
# string1 = BooleanUtils.toStringYesNo(boolean2)
# int1 = BooleanUtils.toInteger(True)
# boolean3 = BooleanUtils.toBooleanObject("g6ZV+NRr;F^|I [w8")
# boolean4 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 76, 0, 0)
# __record_result__('test1397', 'FAILING', result)
#
# # Test 15230
# # --- translated method: test15230 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test15230', 'FAILING', result)
#
# # Test 14674
# # --- translated method: test14674 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test14674', 'FAILING', result)
#
# # Test 14326
# # --- translated method: test14326 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test14326', 'FAILING', result)
#
# # Test 523
# # --- translated method: test523 ---
# boolean0 = BooleanUtils.toBoolean(0, 0, (-1363))
# boolean1 = BooleanUtils.toBoolean("|")
# booleanArray0 = JArray(JClass("java.lang.Boolean"))(1)
# boolean2 = Boolean("{}")
# booleanArray0[0] = boolean2
# boolean3 = BooleanUtils.xor(booleanArray0)
# boolean4 = BooleanUtils.isNotFalse(boolean3)
# boolean5 = Boolean(True)
# integer0 = BooleanUtils.toIntegerObject(boolean5)
# boolean6 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# booleanArray1 = JArray(JBoolean)(3)
# booleanArray1[0] = JBoolean(boolean2)
# booleanArray1[1] = False
# booleanArray1[2] = False
# boolean7 = BooleanUtils.xor(booleanArray1)
# boolean8 = BooleanUtils.xor(booleanArray0)
# int0 = BooleanUtils.toInteger(False, 0, (-1840700267))
# boolean9 = BooleanUtils.toBooleanObject(JInt(0))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, (-1363), 5, (-255))
# __record_result__('test523', 'FAILING', result)
#
# # Test 83
# # --- translated method: test83 ---
# boolean0 = Boolean.valueOf(False)
# string0 = BooleanUtils.toStringOnOff(boolean0)
# boolean1 = BooleanUtils.isNotTrue(boolean0)
# booleanUtils0 = BooleanUtils()
# boolean2 = BooleanUtils.toBoolean((-2599), (-2599), (-2599))
# booleanArray0 = JArray(JBoolean)(5)
# booleanArray0[0] = False
# booleanArray0[1] = True
# booleanArray0[2] = False
# booleanArray0[3] = True
# booleanArray0[4] = False
# boolean3 = BooleanUtils.xor(booleanArray0)
# integer0 = BooleanUtils.toIntegerObject(True)
# boolean4 = BooleanUtils.toBoolean("off")
# int0 = BooleanUtils.toInteger(True)
# integer1 = Integer(0)
# boolean5 = BooleanUtils.toBooleanObject(integer0, integer1, integer0, integer1)
# integer2 = BooleanUtils.toIntegerObject(boolean5)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, (-1027), (-382), 43)
# __record_result__('test83', 'FAILING', result)
#
# # Test 13440
# # --- translated method: test13440 ---
# boolean0 = BooleanUtils.toBoolean("ou")
# boolean1 = BooleanUtils.toBoolean("Qv*F")
# boolean2 = BooleanUtils.toBooleanObject(JInt(110))
# boolean3 = BooleanUtils.toBooleanObject(JInt(2187))
# integer0 = Integer.getInteger("deects4j.instrumentatioj.enabled", 120)
# booleanArray0 = JArray(JClass("java.lang.Boolean"))(3)
# booleanArray0[0] = boolean3
# booleanArray0[1] = boolean3
# booleanArray0[2] = boolean3
# boolean4 = BooleanUtils.xor(booleanArray0)
# integer1 = BooleanUtils.toIntegerObject(boolean4, integer0, integer0, integer0)
# boolean5 = BooleanUtils.toBoolean("Array is empty")
# boolean6 = BooleanUtils.toBoolean("zz$")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "%GCI", "Array is empty", "ift<*|tU")
# __record_result__('test13440', 'FAILING', result)
#
# # Test 12966
# # --- translated method: test12966 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test12966', 'FAILING', result)
#
# # Test 12146
# # --- translated method: test12146 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test12146', 'FAILING', result)
#
# # Test 8991
# # --- translated method: test8991 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test8991', 'FAILING', result)
#
# # Test 15465
# # --- translated method: test15465 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test15465', 'FAILING', result)
#
# # Test 6477
# # --- translated method: test6477 ---
# boolean0 = BooleanUtils.toBoolean("b-")
# boolean1 = BooleanUtils.toBoolean("A blank string is not a valid number")
# int0 = 362
# boolean2 = BooleanUtils.toBoolean("z)K<")
# boolean3 = BooleanUtils.toBooleanObject(False)
# boolean4 = BooleanUtils.toBooleanDefaultIfNull(boolean3, True)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "b-", ", Length: ", "")
# __record_result__('test6477', 'FAILING', result)
#
# # # Test 4276
# # # --- translated method: test4276 ---
# # result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")))
# # __record_result__('test4276', 'FAILING', result)
# # integer0 = BooleanUtils.toIntegerObject(False)
# # boolean1 = BooleanUtils.toBooleanObject(integer0)
# # boolean2 = BooleanUtils.toBoolean("*N")
# # int0 = BooleanUtils.toInteger(False)
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The String did not match any specified value
# # BooleanUtils.toBooleanObject("~({5G&CbtNoY", "CO", JObject(None, JClass("java.lang.String")), "off")
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 3022
# # --- translated method: test3022 ---
# string0 = BooleanUtils.toStringYesNo(True)
# boolean0 = BooleanUtils.toBooleanObject(JInt(108))
# string1 = BooleanUtils.toStringYesNo(True)
# boolean1 = BooleanUtils.toBoolean("yes")
# integer0 = BooleanUtils.toIntegerObject(boolean0)
# boolean2 = BooleanUtils.negate(boolean0)
# boolean3 = BooleanUtils.toBooleanObject(True)
# string2 = BooleanUtils.toStringTrueFalse(True)
# boolean4 = BooleanUtils.toBoolean("True")
# boolean5 = Boolean.valueOf("True")
# boolean6 = Boolean.valueOf("")
# string3 = BooleanUtils.toStringYesNo(True)
# integer1 = Integer((-549))
# integer2 = Integer.valueOf((-549))
# boolean7 = Boolean("dkC|*GG</")
# boolean8 = BooleanUtils.isTrue(boolean7)
# integer3 = Integer(108)
# integer4 = Integer(129)
# integer5 = Integer(4)
# integer6 = Integer((-2022213409))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer5, integer1, integer6)
# __record_result__('test3022', 'FAILING', result)
#
# # Test 578
# # --- translated method: test578 ---
# boolean0 = Boolean("u5UoRRzp[K]:Q?*4|3")
# integer0 = BooleanUtils.toIntegerObject(boolean0)
# string0 = BooleanUtils.toStringTrueFalse(False)
# integer1 = BooleanUtils.toIntegerObject(False)
# boolean1 = BooleanUtils.toBooleanObject(JInt(-744))
# string1 = BooleanUtils.toStringOnOff(boolean1)
# boolean2 = BooleanUtils.toBoolean("on")
# boolean3 = Boolean.valueOf("The String did not match any specified value")
# boolean4 = Boolean.valueOf("on")
# string2 = BooleanUtils.toStringTrueFalse(boolean4)
# string3 = BooleanUtils.toStringYesNo(False)
# integer2 = Integer((-1254))
# integer3 = Integer((-1254))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer0, integer3, integer3)
# __record_result__('test578', 'FAILING', result)
#
# # # Test 339
# # # --- translated method: test339 ---
# # int0 = (-1)
# # integer0 = Integer((-1))
# # boolean0 = BooleanUtils.toBooleanObject(integer0)
# # result = oracle_toBoolean(BooleanUtils, "-0x")
# # __record_result__('test339', 'FAILING', result)
# # boolean2 = BooleanUtils.toBoolean("-0x")
# # integer1 = Integer(362)
# # integer2 = Integer(0)
# # integer3 = Integer((-1))
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The Integer did not match any specified value
# # BooleanUtils.toBooleanObject(integer1, integer2, integer2, integer3)
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # # Test 15
# # # --- translated method: test15 ---
# # boolean0 = BooleanUtils.toBoolean(1098, (-1912), 1098)
# # boolean1 = BooleanUtils.toBooleanObject("B*`GL)d,RIQ/?@")
# # boolean2 = BooleanUtils.isFalse(JObject(None, JClass("java.lang.Boolean")))
# # result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")))
# # __record_result__('test15', 'FAILING', result)
# # boolean4 = BooleanUtils.toBooleanObject(JObject(None, JClass("java.lang.String")))
# # booleanArray0 = JArray(JClass("java.lang.Boolean"))(8)
# # booleanArray0[0] = None
# # booleanArray0[1] = None
# # integer0 = Integer((-2626))
# # boolean5 = BooleanUtils.toBooleanObject(integer0, integer0, JObject(None, JClass("java.lang.Integer")), integer0)
# # booleanArray0[2] = boolean5
# # boolean6 = BooleanUtils.toBooleanObject(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), "", JObject(None, JClass("java.lang.String")))
# # booleanArray0[3] = boolean6
# # booleanArray0[4] = None
# # boolean7 = BooleanUtils.toBooleanObject("B*`GL)d,RIQ/?@", "", "B*`GL)d,RIQ/?@", "")
# # booleanArray0[5] = boolean7
# # booleanArray0[6] = None
# # booleanArray0[7] = None
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The array must not contain any null elements
# # BooleanUtils.xor(booleanArray0)
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 9
# # --- translated method: test9 ---
# integer0 = Integer(0)
# boolean0 = BooleanUtils.toBooleanObject(integer0)
# boolean1 = BooleanUtils.toBoolean("-0x")
# string0 = "<"
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "-0x", "<", "<")
# __record_result__('test9', 'FAILING', result)
#
# # # Test 5
# # # --- translated method: test5 ---
# # int0 = (-947)
# # integer0 = Integer((-947))
# # boolean0 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer0)
# # boolean1 = BooleanUtils.toBoolean("")
# # integer1 = BooleanUtils.toIntegerObject(False)
# # string0 = "a"
# # string1 = BooleanUtils.toString(False, "a", "")
# # boolean2 = True
# # string2 = BooleanUtils.toStringTrueFalse(True)
# # int1 = 0
# # boolean3 = BooleanUtils.toBooleanObject(0, 2140, 0, 0)
# # integer2 = BooleanUtils.toIntegerObject(boolean3)
# # string3 = BooleanUtils.toString(boolean0, "", "no", "True")
# # integer3 = BooleanUtils.toIntegerObject(True)
# # string4 = ""
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The String did not match any specified value
# # BooleanUtils.toBooleanObject("UG", JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), "")
# # } catch(Throwable t) {
# # verifyOracleException(t)
# #
# # __record_result__('test5', 'FAILING', '__no_mut_call_found__')
# # Test 3022
# # --- translated method: test3022 ---
# string0 = BooleanUtils.toStringYesNo(True)
# boolean0 = BooleanUtils.toBooleanObject(JInt(108))
# string1 = BooleanUtils.toStringYesNo(True)
# boolean1 = BooleanUtils.toBoolean("yes")
# integer0 = BooleanUtils.toIntegerObject(boolean0)
# boolean2 = BooleanUtils.negate(boolean0)
# boolean3 = BooleanUtils.toBooleanObject(True)
# string2 = BooleanUtils.toStringTrueFalse(True)
# boolean4 = BooleanUtils.toBoolean("True")
# boolean5 = Boolean.valueOf("True")
# boolean6 = Boolean.valueOf("")
# string3 = BooleanUtils.toStringYesNo(True)
# integer1 = Integer((-549))
# integer2 = Integer.valueOf((-549))
# boolean7 = Boolean("dkC|*GG</")
# boolean8 = BooleanUtils.isTrue(boolean7)
# integer3 = Integer(108)
# integer4 = Integer(129)
# integer5 = Integer(4)
# integer6 = Integer((-2022213409))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer5, integer1, integer6)
# __record_result__('test3022', 'FAILING', result)
#
# # Test 578
# # --- translated method: test578 ---
# boolean0 = Boolean("u5UoRRzp[K]:Q?*4|3")
# integer0 = BooleanUtils.toIntegerObject(boolean0)
# string0 = BooleanUtils.toStringTrueFalse(False)
# integer1 = BooleanUtils.toIntegerObject(False)
# boolean1 = BooleanUtils.toBooleanObject(JInt(-744))
# string1 = BooleanUtils.toStringOnOff(boolean1)
# boolean2 = BooleanUtils.toBoolean("on")
# boolean3 = Boolean.valueOf("The String did not match any specified value")
# boolean4 = Boolean.valueOf("on")
# string2 = BooleanUtils.toStringTrueFalse(boolean4)
# string3 = BooleanUtils.toStringYesNo(False)
# integer2 = Integer((-1254))
# integer3 = Integer((-1254))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer0, integer3, integer3)
# __record_result__('test578', 'FAILING', result)
#
# # Test 9
# # --- translated method: test9_dup1 ---
# integer0 = Integer(0)
# boolean0 = BooleanUtils.toBooleanObject(integer0)
# boolean1 = BooleanUtils.toBoolean("-0x")
# string0 = "<"
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "-0x", "<", "<")
# __record_result__('test9', 'FAILING', result)
#
# # Test 12036
# # --- translated method: test12036 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test12036', 'FAILING', result)
#
# # Test 14159
# # --- translated method: test14159 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test14159', 'FAILING', result)
#
# # Test 344
# # --- translated method: test344 ---
# string0 = BooleanUtils.toStringYesNo(True)
# boolean0 = BooleanUtils.toBooleanObject(False)
# string1 = BooleanUtils.toStringOnOff(boolean0)
# boolean1 = BooleanUtils.isTrue(boolean0)
# boolean2 = BooleanUtils.toBoolean(65, 65, 65)
# int0 = BooleanUtils.toInteger(False)
# boolean3 = BooleanUtils.toBooleanObject(JInt(-769), 0, 0, (-769))
# integer0 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")))
# boolean4 = BooleanUtils.toBoolean("yes")
# integer1 = BooleanUtils.toIntegerObject(False)
# boolean5 = BooleanUtils.toBooleanObject("True")
# integer2 = Integer(0)
# integer3 = Integer((-1316))
# integer4 = Integer(108)
# boolean6 = BooleanUtils.toBooleanObject(integer3, integer3, integer4, integer4)
# boolean7 = Boolean.TRUE
# integer5 = BooleanUtils.toIntegerObject(boolean7)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 0, 108, (-1316))
# __record_result__('test344', 'FAILING', result)
#
# # Test 47
# # --- translated method: test47 ---
# integer0 = Integer(675)
# integer1 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")), integer0, integer0, integer0)
# int0 = BooleanUtils.toInteger(JObject(None, JClass("java.lang.Boolean")), 3280, (-1992), (-1992))
# boolean0 = BooleanUtils.isNotTrue(JObject(None, JClass("java.lang.Boolean")))
# boolean1 = BooleanUtils.toBooleanObject(JInt(675))
# boolean2 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# boolean3 = BooleanUtils.toBooleanObject("False")
# boolean4 = BooleanUtils.isFalse(boolean3)
# integer2 = Integer((-183))
# integer3 = Integer(120)
# boolean5 = BooleanUtils.toBooleanObject(integer0, integer0, integer2, integer3)
# boolean6 = BooleanUtils.toBoolean("O")
# boolean7 = Boolean.FALSE
# boolean8 = BooleanUtils.isNotTrue(boolean7)
# boolean9 = BooleanUtils.isFalse(boolean3)
# boolean10 = BooleanUtils.toBoolean("The Array must not be None")
# string0 = BooleanUtils.toStringTrueFalse(boolean1)
# string1 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 68, 3254, 2)
# __record_result__('test47', 'FAILING', result)
#
# # Test 13730
# # --- translated method: test13730 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test13730', 'FAILING', result)
#
# # Test 4983
# # --- translated method: test4983 ---
# boolean0 = BooleanUtils.toBoolean("amM[w!DyTvemB/eI%", "amM[w!DyTvemB/eI%", "amM[w!DyTvemB/eI%")
# string0 = BooleanUtils.toStringTrueFalse(True)
# booleanUtils0 = BooleanUtils()
# boolean1 = BooleanUtils.toBoolean("t`pm")
# boolean2 = BooleanUtils.toBoolean("True")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "True", "', is neither of type Map.Entry nor an Array", "3rray Selement ")
# __record_result__('test4983', 'FAILING', result)
#
# # Test 3301
# # --- translated method: test3301 ---
# integer0 = Integer(1485)
# integer1 = Integer((-1))
# integer2 = Integer(1485)
# boolean0 = BooleanUtils.toBooleanObject(integer0, integer1, integer1, integer2)
# string0 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# string1 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# integer3 = BooleanUtils.toIntegerObject(True)
# boolean1 = BooleanUtils.toBoolean("&ea")
# integer4 = Integer.valueOf(0)
# integer5 = Integer(0)
# boolean2 = BooleanUtils.toBooleanObject(integer4, integer5, integer3, integer0)
# boolean3 = BooleanUtils.toBoolean("fn")
# string2 = ""
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")), ", '", "")
# __record_result__('test3301', 'FAILING', result)
#
# # Test 2889
# # --- translated method: test2889 ---
# boolean0 = BooleanUtils.toBoolean("amM[w!DyTvemB/eIb%")
# boolean1 = BooleanUtils.toBooleanObject(JInt(-2179))
# boolean2 = BooleanUtils.toBoolean(boolean1)
# string0 = BooleanUtils.toStringTrueFalse(True)
# booleanUtils0 = BooleanUtils()
# boolean3 = BooleanUtils.toBoolean("t`pm")
# string1 = "True"
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "amM[w!DyTvemB/eIb%", "True", "True")
# __record_result__('test2889', 'FAILING', result)
#
# # Test 2012
# # --- translated method: test2012 ---
# boolean0 = BooleanUtils.toBoolean("[P")
# integer0 = BooleanUtils.toIntegerObject(True)
# string0 = BooleanUtils.toStringTrueFalse(False)
# booleanUtils0 = BooleanUtils()
# boolean1 = BooleanUtils.toBooleanObject(JInt(-1894), (-1894), 1872, (-1894))
# boolean2 = BooleanUtils.toBoolean("on")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "/2{:r3", ",`LD.", ",`LD.")
# __record_result__('test2012', 'FAILING', result)
#
# # Test 1889
# # --- translated method: test1889 ---
# integer0 = BooleanUtils.toIntegerObject(False)
# integer1 = Integer.valueOf(84)
# boolean0 = BooleanUtils.toBoolean(integer0, integer0, integer1)
# string0 = "-0x"
# boolean1 = BooleanUtils.toBooleanObject("-0x")
# boolean2 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.Boolean")))
# boolean3 = BooleanUtils.toBoolean("-0x")
# integer2 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")))
# integer3 = Integer(84)
# integer4 = Integer(38)
# boolean4 = BooleanUtils.toBooleanObject(JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")), integer3, integer4)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 38, 84, 114)
# __record_result__('test1889', 'FAILING', result)
#
# # Test 127
# # --- translated method: test127 ---
# int0 = (-2402)
# boolean0 = BooleanUtils.toBooleanObject(JInt(-2402), (-2402), 0, (-2402))
# integer0 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")))
# integer1 = Integer(0)
# integer2 = BooleanUtils.toIntegerObject(False, JObject(None, JClass("java.lang.Integer")), integer1)
# boolean1 = BooleanUtils.toBooleanObject(False)
# boolean2 = BooleanUtils.isFalse(boolean1)
# integer3 = Integer(0)
# integer4 = BooleanUtils.toIntegerObject(True, JObject(None, JClass("java.lang.Integer")), integer3)
# string0 = BooleanUtils.toStringYesNo(False)
# boolean3 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.Boolean")))
# string1 = BooleanUtils.toStringTrueFalse(False)
# booleanUtils0 = BooleanUtils()
# boolean4 = BooleanUtils.toBoolean("no")
# string2 = ""
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "", "C&lcI", "The array must not contain any None elements")
# __record_result__('test127', 'FAILING', result)
#
# # Test 63
# # --- translated method: test63 ---
# int0 = 1485
# integer0 = Integer(1485)
# integer1 = Integer((-1))
# integer2 = Integer(1485)
# boolean0 = BooleanUtils.toBooleanObject(integer0, integer1, integer1, integer2)
# string0 = BooleanUtils.toStringTrueFalse(JObject(None, JClass("java.lang.Boolean")))
# string1 = BooleanUtils.toString(True, JObject(None, JClass("java.lang.String")), "X:DTpyq|r3T")
# string2 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# integer3 = BooleanUtils.toIntegerObject(True)
# boolean1 = BooleanUtils.toBoolean("&ea")
# booleanUtils0 = BooleanUtils()
# integer4 = Integer.valueOf(0)
# integer5 = Integer(0)
# boolean2 = BooleanUtils.toBooleanObject(integer4, integer5, integer3, integer0)
# boolean3 = BooleanUtils.toBoolean("SfvA")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")), ", '", "")
# __record_result__('test63', 'FAILING', result)
#
# # Test 13
# # --- translated method: test13 ---
# boolean0 = BooleanUtils.toBoolean("]\"-tE:Y")
# int0 = 0
# boolean1 = BooleanUtils.toBoolean(0)
# int1 = (-1046)
# integer0 = Integer((-1046))
# string0 = "False"
# integer1 = Integer.getInteger("False")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer0, JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")))
# __record_result__('test13', 'FAILING', result)
#
# # Test 1889
# # --- translated method: test1889 ---
# integer0 = BooleanUtils.toIntegerObject(False)
# integer1 = Integer.valueOf(84)
# boolean0 = BooleanUtils.toBoolean(integer0, integer0, integer1)
# string0 = "-0x"
# boolean1 = BooleanUtils.toBooleanObject("-0x")
# boolean2 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.Boolean")))
# boolean3 = BooleanUtils.toBoolean("-0x")
# integer2 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")))
# integer3 = Integer(84)
# integer4 = Integer(38)
# boolean4 = BooleanUtils.toBooleanObject(JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")), integer3, integer4)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 38, 84, 114)
# __record_result__('test1889', 'FAILING', result)
#
# # Test 127
# # --- translated method: test127 ---
# int0 = (-2402)
# boolean0 = BooleanUtils.toBooleanObject(JInt(-2402), (-2402), 0, (-2402))
# integer0 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")))
# integer1 = Integer(0)
# integer2 = BooleanUtils.toIntegerObject(False, JObject(None, JClass("java.lang.Integer")), integer1)
# boolean1 = BooleanUtils.toBooleanObject(False)
# boolean2 = BooleanUtils.isFalse(boolean1)
# integer3 = Integer(0)
# integer4 = BooleanUtils.toIntegerObject(True, JObject(None, JClass("java.lang.Integer")), integer3)
# string0 = BooleanUtils.toStringYesNo(False)
# boolean3 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.Boolean")))
# string1 = BooleanUtils.toStringTrueFalse(False)
# booleanUtils0 = BooleanUtils()
# boolean4 = BooleanUtils.toBoolean("no")
# string2 = ""
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "", "C&lcI", "The array must not contain any None elements")
# __record_result__('test127', 'FAILING', result)
#
# # Test 63
# # --- translated method: test63 ---
# int0 = 1485
# integer0 = Integer(1485)
# integer1 = Integer((-1))
# integer2 = Integer(1485)
# boolean0 = BooleanUtils.toBooleanObject(integer0, integer1, integer1, integer2)
# string0 = BooleanUtils.toStringTrueFalse(JObject(None, JClass("java.lang.Boolean")))
# string1 = BooleanUtils.toString(True, JObject(None, JClass("java.lang.String")), "X:DTpyq|r3T")
# string2 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# integer3 = BooleanUtils.toIntegerObject(True)
# boolean1 = BooleanUtils.toBoolean("&ea")
# booleanUtils0 = BooleanUtils()
# integer4 = Integer.valueOf(0)
# integer5 = Integer(0)
# boolean2 = BooleanUtils.toBooleanObject(integer4, integer5, integer3, integer0)
# boolean3 = BooleanUtils.toBoolean("SfvA")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, JObject(None, JClass("java.lang.String")), ", '", "")
# __record_result__('test63', 'FAILING', result)
#
# # Test 13
# # --- translated method: test13_dup1 ---
# boolean0 = BooleanUtils.toBoolean("]\"-tE:Y")
# int0 = 0
# boolean1 = BooleanUtils.toBoolean(0)
# int1 = (-1046)
# integer0 = Integer((-1046))
# string0 = "False"
# integer1 = Integer.getInteger("False")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer0, JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")))
# __record_result__('test13', 'FAILING', result)
#
# # Test 15446
# # --- translated method: test15446 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test15446', 'FAILING', result)
#
# # Test 11224
# # --- translated method: test11224 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test11224', 'FAILING', result)
#
# # Test 2849
# # --- translated method: test2849 ---
# boolean0 = BooleanUtils.toBooleanObject(JInt(121))
# string0 = BooleanUtils.toStringOnOff(False)
# integer0 = BooleanUtils.toIntegerObject(False)
# integer1 = Integer(69)
# boolean1 = BooleanUtils.toBoolean(integer0, integer0, integer1)
# boolean2 = BooleanUtils.toBooleanObject(JInt(83))
# boolean3 = BooleanUtils.toBoolean(boolean2)
# boolean4 = Boolean.FALSE
# boolean5 = BooleanUtils.isNotTrue(boolean4)
# boolean6 = BooleanUtils.toBoolean("off")
# string1 = BooleanUtils.toStringOnOff(False)
# int0 = 45
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 69, 45, 83)
# __record_result__('test2849', 'FAILING', result)
#
# # Test 31
# # --- translated method: test31 ---
# booleanArray0 = JArray(JClass("java.lang.Boolean"))(1)
# boolean0 = BooleanUtils.toBooleanObject(True)
# booleanArray0[0] = boolean0
# boolean1 = BooleanUtils.xor(booleanArray0)
# boolean2 = BooleanUtils.isNotTrue(boolean1)
# integer0 = Integer(1336)
# integer1 = BooleanUtils.toIntegerObject(True, integer0, JObject(None, JClass("java.lang.Integer")))
# string0 = BooleanUtils.toStringTrueFalse(True)
# string1 = BooleanUtils.toStringOnOff(True)
# boolean3 = BooleanUtils.toBoolean("True")
# integer2 = Integer(43)
# integer3 = BooleanUtils.toIntegerObject(True, JObject(None, JClass("java.lang.Integer")), integer2)
# boolean4 = BooleanUtils.toBooleanObject("on", "on", "True", "True")
# string2 = BooleanUtils.toStringOnOff(boolean0)
# integer4 = BooleanUtils.toIntegerObject(False)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, 0, (-2165), (-296))
# __record_result__('test31', 'FAILING', result)
#
# # Test 15
# # --- translated method: test15 ---
# boolean0 = Boolean.FALSE
# string0 = BooleanUtils.toStringOnOff(boolean0)
# boolean1 = BooleanUtils.toBoolean("off")
# boolean2 = BooleanUtils.isNotFalse(boolean0)
# string1 = "2J)wSe[jcI"
# boolean3 = BooleanUtils.toBooleanObject("2J)wSe[jcI")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "off", "The Integer did not match either specified value", "2J)wSe[jcI")
# __record_result__('test15', 'FAILING', result)
#
# # Test 12256
# # --- translated method: test12256 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test12256', 'FAILING', result)
#
# # Test 4214
# # --- translated method: test4214 ---
# boolean0 = BooleanUtils.toBooleanObject(JInt(900))
# boolean1 = BooleanUtils.isFalse(boolean0)
# string0 = "True"
# boolean2 = BooleanUtils.toBoolean("True")
# integer0 = Integer(900)
# boolean3 = BooleanUtils.toBooleanObject(integer0)
# boolean4 = BooleanUtils.toBoolean("True")
# integer1 = Integer(900)
# int0 = 101
# integer2 = Integer(101)
# int1 = (-1)
# integer3 = Integer((-1))
# integer4 = Integer(900)
# integer5 = Integer(759)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer3, integer4, integer5)
# __record_result__('test4214', 'FAILING', result)
#
# # Test 16852
# # --- translated method: test16852 ---
# boolean0 = BooleanUtils.toBoolean("O7")
# boolean1 = Boolean.valueOf(">ry+*?h@yZUo5v")
# boolean2 = BooleanUtils.isNotTrue(boolean1)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "O7", "/q}C**", "%0Bb,Uc@5I5*=-JMB=")
# __record_result__('test16852', 'FAILING', result)
#
# # Test 15713
# # --- translated method: test15713 ---
# boolean0 = BooleanUtils.toBooleanObject(False)
# boolean1 = BooleanUtils.toBoolean("I!")
# string0 = "U;L%"
# boolean2 = BooleanUtils.toBoolean("U;L%")
# boolean3 = BooleanUtils.toBooleanDefaultIfNull(boolean0, False)
# boolean4 = BooleanUtils.toBoolean("[lh")
# boolean5 = BooleanUtils.toBoolean("[lh")
# string1 = BooleanUtils.toStringTrueFalse(boolean0)
# integer0 = Integer(84)
# integer1 = Integer(57)
# integer2 = Integer(57)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer0, integer1, integer2)
# __record_result__('test15713', 'FAILING', result)
#
# # # Test 3019
# # # --- translated method: test3019 ---
# # boolean0 = Boolean.FALSE
# # string0 = BooleanUtils.toStringOnOff(boolean0)
# # result = oracle_toBoolean(BooleanUtils, "off")
# # __record_result__('test3019', 'FAILING', result)
# # booleanUtils0 = BooleanUtils()
# # integer0 = Integer((-100))
# # integer1 = Integer((-100))
# # integer2 = Integer(79)
# # boolean2 = BooleanUtils.toBooleanObject(integer0, integer1, integer0, integer2)
# # boolean3 = Boolean("off")
# # boolean4 = Boolean(False)
# # string1 = ":"
# # string2 = "G/0;QN"
# # boolean5 = BooleanUtils.toBoolean("%es")
# # boolean6 = Boolean.TRUE
# # boolean7 = Boolean.FALSE
# # boolean8 = Boolean.TRUE
# # string3 = BooleanUtils.toStringOnOff(boolean7)
# # boolean9 = Boolean.FALSE
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The String did not match any specified value
# # BooleanUtils.toBooleanObject(":", "off", "649x{AObvLA!ad{%<", "G/0;QN")
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # # Test 1775
# # # --- translated method: test1775 ---
# # boolean0 = Boolean.valueOf(True)
# # string0 = BooleanUtils.toStringTrueFalse(True)
# # boolean1 = BooleanUtils.toBoolean("True")
# # boolean2 = BooleanUtils.isNotFalse(boolean0)
# # result = oracle_toBoolean(BooleanUtils, (-2698), (-2698), (-2964))
# # __record_result__('test1775', 'FAILING', result)
# # boolean4 = BooleanUtils.toBooleanObject(1)
# # integer0 = Integer((-1609))
# # boolean5 = BooleanUtils.toBooleanObject(integer0)
# # string1 = BooleanUtils.toStringYesNo(True)
# # int0 = Integer((-1609))
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The Array must not be null
# # BooleanUtils.xor((boolean[]) None)
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 947
# # --- translated method: test947 ---
# boolean0 = Boolean.valueOf(False)
# string0 = BooleanUtils.toStringOnOff(boolean0)
# boolean1 = BooleanUtils.toBoolean("off")
# boolean2 = BooleanUtils.isNotFalse(boolean0)
# boolean3 = BooleanUtils.toBoolean((-2698), (-2698), (-2964))
# boolean4 = BooleanUtils.toBooleanObject(JInt(1))
# integer0 = Integer((-1609))
# boolean5 = BooleanUtils.toBooleanObject(integer0)
# string1 = BooleanUtils.toStringYesNo(False)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "}Zh5)QX 0h`", "", "', is neither of type Map.Entry nor an Array")
# __record_result__('test947', 'FAILING', result)
#
# # Test 679
# # --- translated method: test679 ---
# boolean0 = Boolean.valueOf(True)
# string0 = BooleanUtils.toStringOnOff(boolean0)
# boolean1 = BooleanUtils.toBoolean("on")
# boolean2 = BooleanUtils.isNotFalse(boolean0)
# boolean3 = BooleanUtils.toBoolean((-2698), (-2698), (-2964))
# boolean4 = BooleanUtils.toBooleanObject(JInt(1))
# int0 = (-1609)
# integer0 = Integer((-1609))
# boolean5 = BooleanUtils.toBooleanObject(integer0)
# string1 = BooleanUtils.toStringYesNo(True)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "}Zh5)QX 0h`", "", "', is neither of type Map.Entry nor an Array")
# __record_result__('test679', 'FAILING', result)
#
# # Test 947
# # --- translated method: test947 ---
# boolean0 = Boolean.valueOf(False)
# string0 = BooleanUtils.toStringOnOff(boolean0)
# boolean1 = BooleanUtils.toBoolean("off")
# boolean2 = BooleanUtils.isNotFalse(boolean0)
# boolean3 = BooleanUtils.toBoolean((-2698), (-2698), (-2964))
# boolean4 = BooleanUtils.toBooleanObject(JInt(1))
# integer0 = Integer((-1609))
# boolean5 = BooleanUtils.toBooleanObject(integer0)
# string1 = BooleanUtils.toStringYesNo(False)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "}Zh5)QX 0h`", "", "', is neither of type Map.Entry nor an Array")
# __record_result__('test947', 'FAILING', result)
#
# # Test 679
# # --- translated method: test679 ---
# boolean0 = Boolean.valueOf(True)
# string0 = BooleanUtils.toStringOnOff(boolean0)
# boolean1 = BooleanUtils.toBoolean("on")
# boolean2 = BooleanUtils.isNotFalse(boolean0)
# boolean3 = BooleanUtils.toBoolean((-2698), (-2698), (-2964))
# boolean4 = BooleanUtils.toBooleanObject(JInt(1))
# int0 = (-1609)
# integer0 = Integer((-1609))
# boolean5 = BooleanUtils.toBooleanObject(integer0)
# string1 = BooleanUtils.toStringYesNo(True)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "}Zh5)QX 0h`", "", "', is neither of type Map.Entry nor an Array")
# __record_result__('test679', 'FAILING', result)
#
# # Test 11785
# # --- translated method: test11785 ---
# string0 = BooleanUtils.toStringOnOff(True)
# boolean0 = BooleanUtils.toBoolean("__")
# boolean1 = BooleanUtils.toBooleanObject(JInt(-1732))
# boolean2 = BooleanUtils.toBoolean("Im")
# integer0 = Integer((-2706))
# integer1 = Integer(45)
# boolean3 = BooleanUtils.toBoolean("on")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "Im", "__", "T(Rx[%8{lYT=")
# __record_result__('test11785', 'FAILING', result)
#
# # Test 11370
# # --- translated method: test11370 ---
# string0 = BooleanUtils.toStringOnOff(True)
# boolean0 = BooleanUtils.toBoolean("__")
# boolean1 = BooleanUtils.toBooleanObject(JInt(-1732))
# boolean2 = BooleanUtils.toBoolean("Im")
# integer0 = Integer((-2706))
# integer1 = Integer(45)
# boolean3 = BooleanUtils.toBoolean("on")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "Im", "__", "T(RT[%R{lYT=")
# __record_result__('test11370', 'FAILING', result)
#
# # # Test 11807
# # # --- translated method: test11807 ---
# # result = oracle_toBoolean(BooleanUtils, "[s]")
# # __record_result__('test11807', 'FAILING', result)
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The Array must not be null
# # BooleanUtils.xor((Boolean[]) None)
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 11861
# # --- translated method: test11861 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test11861', 'FAILING', result)
#
# # Test 1820
# # --- translated method: test1820 ---
# boolean0 = Boolean(False)
# string0 = BooleanUtils.toStringOnOff(boolean0)
# integer0 = Integer((-1325))
# integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0)
# integer2 = Integer((-1957))
# integer3 = Integer(101)
# boolean1 = BooleanUtils.toBooleanObject(integer2, integer1, integer3, integer2)
# string1 = BooleanUtils.toStringYesNo(JObject(None, JClass("java.lang.Boolean")))
# string2 = BooleanUtils.toStringOnOff(False)
# string3 = BooleanUtils.toStringOnOff(False)
# boolean2 = BooleanUtils.toBoolean("off")
# boolean3 = BooleanUtils.toBoolean("off")
# integer4 = Integer(1861)
# integer5 = Integer(2556)
# integer6 = Integer((-1989))
# integer7 = Integer(101)
# integer8 = Integer(346)
# integer9 = Integer(346)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer7, integer8, integer9)
# __record_result__('test1820', 'FAILING', result)
#
# # Test 1334
# # --- translated method: test1334 ---
# int0 = BooleanUtils.toInteger(False)
# boolean0 = BooleanUtils.toBoolean("[s]b")
# boolean1 = BooleanUtils.toBooleanObject(False)
# boolean2 = BooleanUtils.isNotFalse(boolean1)
# string0 = BooleanUtils.toStringYesNo(True)
# boolean3 = BooleanUtils.toBooleanObject("yes", "[s]b", "yes", "")
# boolean4 = BooleanUtils.isNotFalse(boolean1)
# boolean5 = BooleanUtils.toBoolean("yes")
# int1 = BooleanUtils.toInteger(True)
# integer0 = Integer(2892)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "[s]b", "__", "N?4>lo!]")
# __record_result__('test1334', 'FAILING', result)
#
# # # Test 1071
# # # --- translated method: test1071 ---
# # result = oracle_toBoolean(BooleanUtils, 2192)
# # __record_result__('test1071', 'FAILING', result)
# # boolean1 = BooleanUtils.toBooleanObject(")OEr\u0000<")
# # string0 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# # boolean2 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# # boolean3 = BooleanUtils.toBooleanObject(True)
# # boolean4 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
# # string1 = BooleanUtils.toStringYesNo(True)
# # string2 = "%but!"
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The String did not match any specified value
# # BooleanUtils.toBooleanObject("%but!", "yes", "c+\"+", JObject(None, JClass("java.lang.String")))
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 900
# # --- translated method: test900 ---
# integer0 = Integer((-201))
# boolean0 = BooleanUtils.toBooleanObject(integer0)
# boolean1 = BooleanUtils.isTrue(boolean0)
# string0 = BooleanUtils.toString(True, "", "")
# boolean2 = BooleanUtils.toBoolean("gF`J;0!C}O_T*4Jg;")
# boolean3 = BooleanUtils.toBoolean("", "", "")
# string1 = BooleanUtils.toStringYesNo(boolean0)
# string2 = BooleanUtils.toStringOnOff(True)
# string3 = BooleanUtils.toStringOnOff(True)
# boolean4 = BooleanUtils.toBoolean("on")
# boolean5 = BooleanUtils.toBoolean("~0\"q2I=Ggtlb:")
# integer1 = Integer((-1935171849))
# integer2 = Integer(2377)
# integer3 = Integer(111)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer3, integer2, integer2)
# __record_result__('test900', 'FAILING', result)
#
# # # Test 145
# # # --- translated method: test145 ---
# # boolean0 = BooleanUtils.toBooleanObject("zIx$")
# # integer0 = Integer(0)
# # integer1 = Integer(0)
# # integer2 = Integer(0)
# # result = oracle_toBoolean(BooleanUtils, "zIx$")
# # __record_result__('test145', 'FAILING', result)
# # string0 = BooleanUtils.toStringTrueFalse(False)
# # integer3 = BooleanUtils.toIntegerObject(False)
# # int0 = 1991
# # int1 = 79
# # int2 = BooleanUtils.toInteger(JObject(None, JClass("java.lang.Boolean")), 1991, 79, 1516)
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The String did not match any specified value
# # BooleanUtils.toBooleanObject("", "False", " V4D)!cP-OV", "K=4>WR<0X'$w?YcW-")
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 71
# # --- translated method: test71 ---
# boolean0 = Boolean(False)
# string0 = BooleanUtils.toStringOnOff(boolean0)
# integer0 = Integer((-1325))
# integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0)
# integer2 = Integer((-1957))
# integer3 = Integer(101)
# boolean1 = BooleanUtils.toBooleanObject(integer2, integer1, integer3, integer2)
# boolean2 = BooleanUtils.negate(JObject(None, JClass("java.lang.Boolean")))
# boolean3 = BooleanUtils.isNotTrue(JObject(None, JClass("java.lang.Boolean")))
# string1 = BooleanUtils.toStringTrueFalse(True)
# string2 = BooleanUtils.toStringYesNo(JObject(None, JClass("java.lang.Boolean")))
# string3 = BooleanUtils.toStringOnOff(False)
# string4 = BooleanUtils.toStringOnOff(False)
# boolean4 = BooleanUtils.toBoolean("True")
# boolean5 = BooleanUtils.toBoolean("True")
# integer4 = Integer((-1957))
# integer5 = Integer((-1))
# integer6 = Integer(101)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer4, integer5, integer6)
# __record_result__('test71', 'FAILING', result)
#
# # # Test 9
# # # --- translated method: test9 ---
# # int0 = BooleanUtils.toInteger(True)
# # boolean0 = BooleanUtils.toBoolean(1)
# # string0 = BooleanUtils.toStringOnOff(True)
# # boolean1 = BooleanUtils.toBoolean("")
# # result = oracle_toBoolean(BooleanUtils, 1, 1, 1)
# # __record_result__('test9', 'FAILING', result)
# # string1 = BooleanUtils.toStringTrueFalse(False)
# # int1 = (-2007)
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The Integer did not match any specified value
# # BooleanUtils.toBooleanObject(1, 0, (-2007), 69)
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 11370
# # --- translated method: test11370 ---
# string0 = BooleanUtils.toStringOnOff(True)
# boolean0 = BooleanUtils.toBoolean("__")
# boolean1 = BooleanUtils.toBooleanObject(JInt(-1732))
# boolean2 = BooleanUtils.toBoolean("Im")
# integer0 = Integer((-2706))
# integer1 = Integer(45)
# boolean3 = BooleanUtils.toBoolean("on")
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "Im", "__", "T(RT[%R{lYT=")
# __record_result__('test11370', 'FAILING', result)
#
# # # Test 11807
# # # --- translated method: test11807 ---
# # result = oracle_toBoolean(BooleanUtils, "[s]")
# # __record_result__('test11807', 'FAILING', result)
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The Array must not be null
# # BooleanUtils.xor((Boolean[]) None)
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 11861
# # --- translated method: test11861 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test11861', 'FAILING', result)
#
# # Test 1820
# # --- translated method: test1820 ---
# boolean0 = Boolean(False)
# string0 = BooleanUtils.toStringOnOff(boolean0)
# integer0 = Integer((-1325))
# integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0)
# integer2 = Integer((-1957))
# integer3 = Integer(101)
# boolean1 = BooleanUtils.toBooleanObject(integer2, integer1, integer3, integer2)
# string1 = BooleanUtils.toStringYesNo(JObject(None, JClass("java.lang.Boolean")))
# string2 = BooleanUtils.toStringOnOff(False)
# string3 = BooleanUtils.toStringOnOff(False)
# boolean2 = BooleanUtils.toBoolean("off")
# boolean3 = BooleanUtils.toBoolean("off")
# integer4 = Integer(1861)
# integer5 = Integer(2556)
# integer6 = Integer((-1989))
# integer7 = Integer(101)
# integer8 = Integer(346)
# integer9 = Integer(346)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer7, integer8, integer9)
# __record_result__('test1820', 'FAILING', result)
#
# # Test 1334
# # --- translated method: test1334 ---
# int0 = BooleanUtils.toInteger(False)
# boolean0 = BooleanUtils.toBoolean("[s]b")
# boolean1 = BooleanUtils.toBooleanObject(False)
# boolean2 = BooleanUtils.isNotFalse(boolean1)
# string0 = BooleanUtils.toStringYesNo(True)
# boolean3 = BooleanUtils.toBooleanObject("yes", "[s]b", "yes", "")
# boolean4 = BooleanUtils.isNotFalse(boolean1)
# boolean5 = BooleanUtils.toBoolean("yes")
# int1 = BooleanUtils.toInteger(True)
# integer0 = Integer(2892)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "[s]b", "__", "N?4>lo!]")
# __record_result__('test1334', 'FAILING', result)
#
# # # Test 1071
# # # --- translated method: test1071 ---
# # result = oracle_toBoolean(BooleanUtils, 2192)
# # __record_result__('test1071', 'FAILING', result)
# # boolean1 = BooleanUtils.toBooleanObject(")OEr\u0000<")
# # string0 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
# # boolean2 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
# # boolean3 = BooleanUtils.toBooleanObject(True)
# # boolean4 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
# # string1 = BooleanUtils.toStringYesNo(True)
# # string2 = "%but!"
# # # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # # The String did not match any specified value
# # BooleanUtils.toBooleanObject("%but!", "yes", "c+\"+", JObject(None, JClass("java.lang.String")))
# # } catch(Throwable t) {
# # verifyOracleException(t)
#
# # Test 900
# # --- translated method: test900 ---
# integer0 = Integer((-201))
# boolean0 = BooleanUtils.toBooleanObject(integer0)
# boolean1 = BooleanUtils.isTrue(boolean0)
# string0 = BooleanUtils.toString(True, "", "")
# boolean2 = BooleanUtils.toBoolean("gF`J;0!C}O_T*4Jg;")
# boolean3 = BooleanUtils.toBoolean("", "", "")
# string1 = BooleanUtils.toStringYesNo(boolean0)
# string2 = BooleanUtils.toStringOnOff(True)
# string3 = BooleanUtils.toStringOnOff(True)
# boolean4 = BooleanUtils.toBoolean("on")
# boolean5 = BooleanUtils.toBoolean("~0\"q2I=Ggtlb:")
# integer1 = Integer((-1935171849))
# integer2 = Integer(2377)
# integer3 = Integer(111)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer3, integer2, integer2)
# __record_result__('test900', 'FAILING', result)
#
# # Test 11861
# # --- translated method: test11861 ---
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_toBoolean(BooleanUtils, "Tru")
# __record_result__('test11861', 'FAILING', result)
#
# # Test 1820
# # --- translated method: test1820 ---
# boolean0 = Boolean(False)
# string0 = BooleanUtils.toStringOnOff(boolean0)
# integer0 = Integer((-1325))
# integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0)
# integer2 = Integer((-1957))
# integer3 = Integer(101)
# boolean1 = BooleanUtils.toBooleanObject(integer2, integer1, integer3, integer2)
# string1 = BooleanUtils.toStringYesNo(JObject(None, JClass("java.lang.Boolean")))
# string2 = BooleanUtils.toStringOnOff(False)
# string3 = BooleanUtils.toStringOnOff(False)
# boolean2 = BooleanUtils.toBoolean("off")
# boolean3 = BooleanUtils.toBoolean("off")
# integer4 = Integer(1861)
# integer5 = Integer(2556)
# integer6 = Integer((-1989))
# integer7 = Integer(101)
# integer8 = Integer(346)
# integer9 = Integer(346)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The Integer did not match either specified value
# result = oracle_toBoolean(BooleanUtils, integer7, integer8, integer9)
# __record_result__('test1820', 'FAILING', result)
#
# # Test 1334
# # --- translated method: test1334 ---
# int0 = BooleanUtils.toInteger(False)
# boolean0 = BooleanUtils.toBoolean("[s]b")
# boolean1 = BooleanUtils.toBooleanObject(False)
# boolean2 = BooleanUtils.isNotFalse(boolean1)
# string0 = BooleanUtils.toStringYesNo(True)
# boolean3 = BooleanUtils.toBooleanObject("yes", "[s]b", "yes", "")
# boolean4 = BooleanUtils.isNotFalse(boolean1)
# boolean5 = BooleanUtils.toBoolean("yes")
# int1 = BooleanUtils.toInteger(True)
# integer0 = Integer(2892)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# # The String did not match either specified value
# result = oracle_toBoolean(BooleanUtils, "[s]b", "__", "N?4>lo!]")
# __record_result__('test1334', 'FAILING', result)
