import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Math-56b-bundle"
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

# Source: D:\Masterthesis\evorepair_extracted_tests_out1\Math_56\FailingTests.java

from java.io import File
from java.lang import Boolean
from java.lang import Byte
from java.lang import Character
from java.lang import Comparable
from java.lang import Double
from java.lang import Float
from java.lang import Integer
from java.lang import Long
from java.lang import Math
from java.lang import Number
from java.lang import Object
from java.lang import Short
from java.lang import String
from java.lang import System
from java.net import URL
from java.text import DateFormat
from java.text import SimpleDateFormat
from java.time import Clock
from java.time import Instant
from java.time import LocalDate
from java.time import ZoneId
from java.time import ZonedDateTime
from java.time.chrono import HijrahDate
from java.time.chrono import MinguoDate
from java.util import ArrayList
from java.util import Calendar
from java.util import Collection
from java.util import Collections
from java.util import Date
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import LinkedList
from java.util import List
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Spliterator
from java.util import Stack
from java.util import TimeZone
from java.util.function import Consumer
from org.apache.commons.math.util import MultidimensionalCounter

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
# Test 21622
# --- translated method: test21622 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 10918)
__record_result__('test21622', 'FAILING', result)

# Test 840
# --- translated method: test840 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-1)
intArray0[1] = 1109517808
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1500)
__record_result__('test840', 'FAILING', result)

# Test 14232
# --- translated method: test14232 ---
intArray0 = JArray(JInt)(8)
intArray0[6] = 2064
intArray0[4] = (-174)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArray(JInt)(1)
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 484)
__record_result__('test14232', 'FAILING', result)

# Test 12947
# --- translated method: test12947 ---
intArray0 = JArray(JInt)(8)
intArray0[6] = 2064
intArray0[1] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArray(JInt)(1)
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter0.getSizes()
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 64)
__record_result__('test12947', 'FAILING', result)

# Test 12904
# --- translated method: test12904 ---
intArray0 = JArray(JInt)(8)
intArray0[6] = 2064
intArray0[4] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArray(JInt)(1)
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
string0 = multidimensionalCounter0.toString()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 484)
__record_result__('test12904', 'FAILING', result)

# Test 11897
# --- translated method: test11897 ---
intArray0 = JArray(JInt)(8)
intArray0[6] = 2064
intArray0[4] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArray(JInt)(1)
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 177)
__record_result__('test11897', 'FAILING', result)

# Test 11042
# --- translated method: test11042 ---
intArray0 = JArray(JInt)(8)
intArray0[6] = 2064
intArray0[4] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArray(JInt)(1)
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 484)
__record_result__('test11042', 'FAILING', result)

# Test 4761
# --- translated method: test4761 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = (-6)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 48685443)
__record_result__('test4761', 'FAILING', result)

# Test 9692
# --- translated method: test9692 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = (-6)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 48685443)
__record_result__('test9692', 'FAILING', result)

# Test 11313
# --- translated method: test11313 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-1)
intArray0[1] = 1109517808
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 0)
__record_result__('test11313', 'FAILING', result)

# Test 11238
# --- translated method: test11238 ---
intArray0 = JArray(JInt)(8)
intArray0[6] = 2064
intArray0[4] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArray(JInt)(1)
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 180)
__record_result__('test11238', 'FAILING', result)

# Test 13634
# --- translated method: test13634 ---
intArray0 = JArray(JInt)(3)
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 272)
__record_result__('test13634', 'FAILING', result)

# Test 793
# --- translated method: test793 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getCounts(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 10918)
__record_result__('test793', 'FAILING', result)

# Test 3
# --- translated method: test3 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 10918)
__record_result__('test3', 'FAILING', result)

# Test 29726
# --- translated method: test29726 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 1817)
__record_result__('test29726', 'FAILING', result)

# Test 68021
# --- translated method: test68021 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1112
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 276)
__record_result__('test68021', 'FAILING', result)

# Test 71054
# --- translated method: test71054 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1099
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
integer0 = Integer.valueOf(1099)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 136)
__record_result__('test71054', 'FAILING', result)

# Test 6
# --- translated method: test6 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1220
intArray0[1] = 4130
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1220)
__record_result__('test6', 'FAILING', result)

# Test 6971
# --- translated method: test6971 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1220
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 16)
__record_result__('test6971', 'FAILING', result)

# Test 8899
# --- translated method: test8899 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
integer1 = Integer(116)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator()
intArray1 = multidimensionalCounter1.getCounts(0)
intArray2 = multidimensionalCounter0.getCounts(1)
intArray3 = multidimensionalCounter_Iterator0.getCounts()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 157)
__record_result__('test8899', 'FAILING', result)

# Test 7449
# --- translated method: test7449 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
integer1 = Integer(116)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator()
intArray1 = multidimensionalCounter1.getCounts(0)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 2525)
__record_result__('test7449', 'FAILING', result)

# Test 8864
# --- translated method: test8864 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1220
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 16)
__record_result__('test8864', 'FAILING', result)

# Test 3
# --- translated method: test3_dup1 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 1817)
__record_result__('test3', 'FAILING', result)

# Test 6
# --- translated method: test6_dup1 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1112
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 276)
__record_result__('test6', 'FAILING', result)

# Test 5751
# --- translated method: test5751 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter1.getCounts(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 2521)
__record_result__('test5751', 'FAILING', result)

# Test 5683
# --- translated method: test5683 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1099
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 191)
__record_result__('test5683', 'FAILING', result)

# Test 3813
# --- translated method: test3813 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer0 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1817)
__record_result__('test3813', 'FAILING', result)

# Test 3810
# --- translated method: test3810 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter2 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator1 = multidimensionalCounter2.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter2.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
integer1 = multidimensionalCounter_Iterator0.next()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.iterator()
boolean1 = multidimensionalCounter_Iterator3.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 1410)
__record_result__('test3810', 'FAILING', result)

# Test 693
# --- translated method: test693 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1099
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
integer0 = Integer.valueOf(1099)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 136)
__record_result__('test693', 'FAILING', result)

# Test 1476
# --- translated method: test1476 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1220
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(1220)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 87)
__record_result__('test1476', 'FAILING', result)

# Test 1593
# --- translated method: test1593 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 32)
__record_result__('test1593', 'FAILING', result)

# Test 653
# --- translated method: test653 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 1817)
__record_result__('test653', 'FAILING', result)

# Test 483
# --- translated method: test483 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
spliterator0 = multidimensionalCounter0.spliterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 1817)
__record_result__('test483', 'FAILING', result)

# Test 397
# --- translated method: test397 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1817)
__record_result__('test397', 'FAILING', result)

# Test 3879
# --- translated method: test3879 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1220
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 16)
__record_result__('test3879', 'FAILING', result)

# Test 6
# --- translated method: test6_dup2 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 1112
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 276)
__record_result__('test6', 'FAILING', result)

# Test 32566
# --- translated method: test32566 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 624
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
intArray2 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter1 = MultidimensionalCounter(intArray2)
multidimensionalCounter2 = MultidimensionalCounter(intArray1)
intArray3 = multidimensionalCounter2.getSizes()
intArray4 = multidimensionalCounter2.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator()
integer0 = Integer.valueOf(1)
integer1 = multidimensionalCounter_Iterator0.next()
string0 = multidimensionalCounter1.toString()
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
multidimensionalCounter3 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getCount(intArray3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter3, 18)
__record_result__('test32566', 'FAILING', result)

# Test 31718
# --- translated method: test31718 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 624
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
intArray2 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter1 = MultidimensionalCounter(intArray2)
multidimensionalCounter2 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
integer0 = Integer(730)
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 163)
__record_result__('test31718', 'FAILING', result)

# Test 29697
# --- translated method: test29697 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 617
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
integer0 = multidimensionalCounter_Iterator0.next()
integer1 = multidimensionalCounter_Iterator0.next()
intArray1 = multidimensionalCounter0.getCounts(0)
integer2 = multidimensionalCounter_Iterator0.next()
integer3 = multidimensionalCounter_Iterator0.next()
integer4 = Integer(617)
boolean0 = multidimensionalCounter_Iterator0.hasNext()
int0 = multidimensionalCounter0.getSize()
int1 = multidimensionalCounter0.getCount(intArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 273)
__record_result__('test29697', 'FAILING', result)

# Test 32147
# --- translated method: test32147 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-1645)
intArray0[1] = 805
intArray0[2] = 805
intArray0[3] = 805
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(805)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter_Iterator0.getCounts()
intArray3 = multidimensionalCounter_Iterator0.getCounts()
integer0 = Integer(805)
boolean0 = multidimensionalCounter_Iterator0.hasNext()
intArray4 = multidimensionalCounter0.getSizes()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 2930)
__record_result__('test32147', 'FAILING', result)

# Test 30095
# --- translated method: test30095 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-1645)
intArray0[1] = 805
intArray0[2] = 805
intArray0[3] = 805
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(805)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter_Iterator0.getCounts()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 80)
__record_result__('test30095', 'FAILING', result)

# Test 29609
# --- translated method: test29609 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-1645)
intArray0[1] = 805
intArray0[2] = 805
intArray0[3] = 805
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(805)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter_Iterator0.getCounts()
integer0 = Integer(805)
boolean0 = multidimensionalCounter_Iterator0.hasNext()
intArray3 = multidimensionalCounter0.getSizes()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 2930)
__record_result__('test29609', 'FAILING', result)

# Test 23244
# --- translated method: test23244 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 624
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
intArray2 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter1 = MultidimensionalCounter(intArray2)
multidimensionalCounter2 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator()
integer0 = multidimensionalCounter_Iterator0.next()
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
integer1 = Integer(730)
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 154)
__record_result__('test23244', 'FAILING', result)

# Test 33515
# --- translated method: test33515 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-1645)
intArray0[1] = 805
intArray0[2] = 805
intArray0[3] = 805
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(805)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter_Iterator0.getCounts()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 3103)
__record_result__('test33515', 'FAILING', result)

# Test 33811
# --- translated method: test33811 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 624
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 160)
__record_result__('test33811', 'FAILING', result)

# Test 33359
# --- translated method: test33359 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-1645)
intArray0[1] = 805
intArray0[2] = 805
intArray0[3] = 805
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(1847)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 6)
__record_result__('test33359', 'FAILING', result)

# Test 32973
# --- translated method: test32973 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 624
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 18)
__record_result__('test32973', 'FAILING', result)

# Test 33320
# --- translated method: test33320 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 636
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 353)
__record_result__('test33320', 'FAILING', result)

# Test 2931
# --- translated method: test2931 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 617
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 49)
__record_result__('test2931', 'FAILING', result)

# Test 7907
# --- translated method: test7907 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 601
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 6)
__record_result__('test7907', 'FAILING', result)

# Test 29068
# --- translated method: test29068 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9979)
__record_result__('test29068', 'FAILING', result)

# Test 8117
# --- translated method: test8117 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
spliterator1 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test8117', 'FAILING', result)

# Test 3546
# --- translated method: test3546 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-484)
intArray0[1] = (-484)
intArray0[3] = 24
intArray1 = JArray(JInt)(1)
intArray1[0] = 24
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 5)
__record_result__('test3546', 'FAILING', result)

# Test 6159
# --- translated method: test6159 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9958)
__record_result__('test6159', 'FAILING', result)

# Test 17625
# --- translated method: test17625 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 1
intArray0[1] = 709
intArray0[2] = 709
intArray0[3] = 23
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getCounts(9591)
multidimensionalCounter_Iterator2 = multidimensionalCounter0.iterator()
integer0 = multidimensionalCounter_Iterator2.next()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 810)
__record_result__('test17625', 'FAILING', result)

# Test 17543
# --- translated method: test17543 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter0.getCounts(1211)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 810)
__record_result__('test17543', 'FAILING', result)

# Test 7974
# --- translated method: test7974 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 1
intArray0[1] = 709
intArray0[2] = 171
intArray0[3] = 23
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getCounts(9131)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 147)
__record_result__('test7974', 'FAILING', result)

# Test 7866
# --- translated method: test7866 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 1
intArray0[1] = 709
intArray0[2] = 709
intArray0[3] = 23
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getCounts(23)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 386)
__record_result__('test7866', 'FAILING', result)

# Test 6407
# --- translated method: test6407 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 1
intArray0[1] = 709
intArray0[2] = 171
intArray0[3] = 23
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getCounts(23)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 339)
__record_result__('test6407', 'FAILING', result)

# Test 5485
# --- translated method: test5485 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getCounts(1211)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 810)
__record_result__('test5485', 'FAILING', result)

# Test 3652
# --- translated method: test3652 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 1
intArray0[1] = 709
intArray0[2] = 171
intArray0[3] = 23
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getCounts(9591)
integer0 = multidimensionalCounter_Iterator1.next()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 810)
__record_result__('test3652', 'FAILING', result)

# Test 17546
# --- translated method: test17546 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9979)
__record_result__('test17546', 'FAILING', result)

# Test 9256
# --- translated method: test9256 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 810)
__record_result__('test9256', 'FAILING', result)

# Test 17555
# --- translated method: test17555 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9958)
__record_result__('test17555', 'FAILING', result)

# Test 6
# --- translated method: test6_dup3 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
spliterator1 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test6', 'FAILING', result)

# Test 11966
# --- translated method: test11966 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter1.getSizes()
intArray2 = multidimensionalCounter1.getCounts(2)
multidimensionalCounter2 = MultidimensionalCounter(intArray2)
spliterator0 = multidimensionalCounter2.spliterator()
spliterator1 = multidimensionalCounter2.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 178)
__record_result__('test11966', 'FAILING', result)

# Test 11643
# --- translated method: test11643 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = JArray(JInt)(8)
intArray1[0] = (-49995000)
intArray1[1] = (-1)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray2 = multidimensionalCounter0.getCounts(1)
int0 = multidimensionalCounter0.getSize()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1542)
__record_result__('test11643', 'FAILING', result)

# Test 5584
# --- translated method: test5584 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(2)
intArray2 = multidimensionalCounter0.getCounts(2)
spliterator0 = multidimensionalCounter0.spliterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 2989)
__record_result__('test5584', 'FAILING', result)

# Test 6
# --- translated method: test6_dup4 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
spliterator1 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test6', 'FAILING', result)

# Test 3
# --- translated method: test3_dup2 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9979)
__record_result__('test3', 'FAILING', result)

# Test 5463
# --- translated method: test5463 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 2447)
__record_result__('test5463', 'FAILING', result)

# Test 6710
# --- translated method: test6710 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
spliterator1 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test6710', 'FAILING', result)

# Test 6636
# --- translated method: test6636 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9958)
__record_result__('test6636', 'FAILING', result)

# Test 6436
# --- translated method: test6436 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
spliterator1 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9958)
__record_result__('test6436', 'FAILING', result)

# Test 6343
# --- translated method: test6343 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
integer0 = multidimensionalCounter_Iterator0.next()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9958)
__record_result__('test6343', 'FAILING', result)

# Test 4798
# --- translated method: test4798 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
string0 = multidimensionalCounter0.toString()
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9958)
__record_result__('test4798', 'FAILING', result)

# Test 4062
# --- translated method: test4062 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter0.getSizes()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9958)
__record_result__('test4062', 'FAILING', result)

# Test 3774
# --- translated method: test3774 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getSizes()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9958)
__record_result__('test3774', 'FAILING', result)

# Test 6318
# --- translated method: test6318 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test6318', 'FAILING', result)

# Test 6135
# --- translated method: test6135 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
spliterator1 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test6135', 'FAILING', result)

# Test 5931
# --- translated method: test5931 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
spliterator1 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getSizes()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test5931', 'FAILING', result)

# Test 1766
# --- translated method: test1766 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
spliterator1 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test1766', 'FAILING', result)

# Test 584
# --- translated method: test584 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
spliterator1 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test584', 'FAILING', result)

# Test 1742
# --- translated method: test1742 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
spliterator0 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test1742', 'FAILING', result)

# Test 2805
# --- translated method: test2805 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 1668)
__record_result__('test2805', 'FAILING', result)

# Test 4094
# --- translated method: test4094 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test4094', 'FAILING', result)

# Test 2206
# --- translated method: test2206 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test2206', 'FAILING', result)

# Test 4189
# --- translated method: test4189 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test4189', 'FAILING', result)

# Test 5723
# --- translated method: test5723 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getCounts(1211)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test5723', 'FAILING', result)

# Test 6880
# --- translated method: test6880 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 4860)
__record_result__('test6880', 'FAILING', result)

# Test 6374
# --- translated method: test6374 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getSizes()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 4805)
__record_result__('test6374', 'FAILING', result)

# Test 5091
# --- translated method: test5091 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1668
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter1, 9)
__record_result__('test5091', 'FAILING', result)

# Test 3365
# --- translated method: test3365 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getCounts(1211)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 10)
__record_result__('test3365', 'FAILING', result)

# Test 6505
# --- translated method: test6505 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 4851)
__record_result__('test6505', 'FAILING', result)

# Test 6662
# --- translated method: test6662 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1020)
__record_result__('test6662', 'FAILING', result)

# Test 6207
# --- translated method: test6207 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9979)
__record_result__('test6207', 'FAILING', result)

# Test 5783
# --- translated method: test5783 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getSizes()
intArray2 = multidimensionalCounter0.getCounts(1211)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 1668)
__record_result__('test5783', 'FAILING', result)

# Test 12
# --- translated method: test12 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9958)
__record_result__('test12', 'FAILING', result)

# Test 6516
# --- translated method: test6516 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getSizes()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9979)
__record_result__('test6516', 'FAILING', result)

# Test 5336
# --- translated method: test5336 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getCounts(multidimensionalCounter0, 9979)
__record_result__('test5336', 'FAILING', result)
