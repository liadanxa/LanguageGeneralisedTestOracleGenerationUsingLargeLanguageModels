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

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 12218
# --- translated method: test12218 ---
intArray0 = JArray(JInt)(3)
intArray0[0] = (-1)
int0 = 14
intArray1 = JArray(JInt)(2)
intArray1[0] = 14
intArray1[1] = 14
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
int1 = 0
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter1.getSizes()
int2 = 30
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray3 = multidimensionalCounter1.getCounts(30)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter2 = MultidimensionalCounter(intArray2)
intArray4 = multidimensionalCounter1.getCounts(0)
result = oracle_getCounts(multidimensionalCounter0, 30)
__record_result__('test12218', 'PASSING', result)

# Test 10198
# --- translated method: test10198 ---
intArray0 = JArray(JInt)(3)
intArray0[0] = (-1)
intArray1 = JArray(JInt)(2)
intArray1[0] = 14
intArray1[1] = 14
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter1.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray3 = multidimensionalCounter1.getCounts(30)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter2 = MultidimensionalCounter(intArray2)
intArray4 = multidimensionalCounter1.getCounts(0)
result = oracle_getCounts(multidimensionalCounter0, 30)
__record_result__('test10198', 'PASSING', result)

# Test 1731
# --- translated method: test1731 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 242
intArray0[1] = 4342
intArray0[2] = 14
intArray0[3] = 2119
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 2119)
__record_result__('test1731', 'PASSING', result)

# Test 510
# --- translated method: test510 ---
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
multidimensionalCounter2 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter2, 1)
__record_result__('test510', 'PASSING', result)

# Test 825
# --- translated method: test825 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = (-1651)
intArray0[1] = 805
intArray0[2] = 1085
intArray0[3] = 2
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 2)
__record_result__('test825', 'PASSING', result)

# Test 2737
# --- translated method: test2737 ---
intArray0 = JArray(JInt)(6)
intArray0[0] = (-484)
intArray0[1] = (-484)
intArray0[3] = 16
intArray1 = JArray(JInt)(1)
intArray1[0] = 16
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
result = oracle_getCounts(multidimensionalCounter0, 1)
__record_result__('test2737', 'PASSING', result)

# Test 1728
# --- translated method: test1728 ---
intArray0 = JArray(JInt)(6)
intArray0[0] = (-484)
intArray0[1] = (-484)
intArray0[3] = 16
intArray1 = JArray(JInt)(1)
intArray1[0] = 16
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
result = oracle_getCounts(multidimensionalCounter0, 1)
__record_result__('test1728', 'PASSING', result)

# Test 2111
# --- translated method: test2111 ---
intArray0 = JArray(JInt)(4)
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 1211)
__record_result__('test2111', 'PASSING', result)

# Test 2169
# --- translated method: test2169 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
string0 = multidimensionalCounter0.toString()
result = oracle_getCounts(multidimensionalCounter0, 1)
__record_result__('test2169', 'PASSING', result)

# Test 11851
# --- translated method: test11851 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 2)
__record_result__('test11851', 'PASSING', result)

# Test 5921
# --- translated method: test5921 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getSizes()
intArray2 = multidimensionalCounter0.getCounts(0)
result = oracle_getCounts(multidimensionalCounter0, 0)
__record_result__('test5921', 'PASSING', result)

# Test 882
# --- translated method: test882 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getDimension()
intArray1 = multidimensionalCounter0.getSizes()
intArray2 = multidimensionalCounter0.getSizes()
result = oracle_getCounts(multidimensionalCounter0, 1)
__record_result__('test882', 'PASSING', result)

# Test 10621
# --- translated method: test10621 ---
intArray0 = JArray(JInt)(3)
intArray0[0] = 2034
intArray0[1] = 137
intArray0[2] = 15
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 137)
__record_result__('test10621', 'PASSING', result)

# Test 10634
# --- translated method: test10634 ---
intArray0 = JArray(JInt)(3)
intArray0[0] = 2034
int0 = 137
intArray0[1] = 137
int1 = 15
intArray0[2] = 15
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 137)
__record_result__('test10634', 'PASSING', result)

# Test 10458
# --- translated method: test10458 ---
intArray0 = JArray(JInt)(3)
intArray0[0] = 2034
intArray0[1] = 137
int0 = 15
intArray0[2] = 15
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 137)
__record_result__('test10458', 'PASSING', result)

# Test 4756
# --- translated method: test4756 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 2390
int0 = 1139
intArray0[1] = 1139
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 1139)
__record_result__('test4756', 'PASSING', result)

# Test 4755
# --- translated method: test4755 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 2390
intArray0[1] = 1139
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 1139)
__record_result__('test4755', 'PASSING', result)

# Test 4499
# --- translated method: test4499 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 2390
intArray0[1] = 1139
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 1139)
__record_result__('test4499', 'PASSING', result)

# Test 5281
# --- translated method: test5281 ---
intArray0 = JArray(JInt)(2)
intArray0[0] = 2390
int0 = 1158
intArray0[1] = 1158
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 1158)
__record_result__('test5281', 'PASSING', result)

# Test 3576
# --- translated method: test3576 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 7
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 0)
__record_result__('test3576', 'PASSING', result)

# Test 2386
# --- translated method: test2386 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 7
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
result = oracle_getCounts(multidimensionalCounter0, 0)
__record_result__('test2386', 'PASSING', result)

# Test 7952
# --- translated method: test7952 ---
intArray0 = JArray(JInt)(1)
intArray0[0] = 199
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = 1
result = oracle_getCounts(multidimensionalCounter0, 1)
__record_result__('test7952', 'PASSING', result)

# Test 38129
# --- translated method: test38129 ---
intArray0 = JArray(JInt)(5)
intArray0[0] = 1
intArray0[1] = 4089
intArray0[2] = (-249)
intArray0[3] = (-2145680976)
intArray0[4] = 306
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
result = oracle_getCounts(multidimensionalCounter0, 1)
__record_result__('test38129', 'PASSING', result)

# Test 17442
# --- translated method: test17442 ---
intArray0 = JArray(JInt)(5)
intArray0[0] = 1
intArray0[1] = 4089
intArray0[2] = 306
intArray0[3] = (-2145680976)
intArray0[4] = 306
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter0.getCounts(306)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
result = oracle_getCounts(multidimensionalCounter0, 1)
__record_result__('test17442', 'PASSING', result)

# Test 137
# --- translated method: test137 ---
intArray0 = JArray(JInt)(5)
intArray0[0] = 1
intArray0[1] = 1
intArray0[2] = 1
intArray0[3] = 4073
intArray0[4] = 4073
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
result = oracle_getCounts(multidimensionalCounter0, 1)
__record_result__('test137', 'PASSING', result)
