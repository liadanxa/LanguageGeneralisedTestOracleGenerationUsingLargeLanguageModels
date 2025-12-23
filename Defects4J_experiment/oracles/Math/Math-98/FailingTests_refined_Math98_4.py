import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"D:\Masterthesis\d4j\Math-98b-bundle"
JVM11 = r"C:\Program Files\Java\jdk-11\bin\server\jvm.dll"  # ensure Java 11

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
from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.IllegalArgumentException": "thrown when vector length does not match column dimension",
# *** Manual Post Processing: failing argument not fully added.
    "java.lang.ArrayIndexOutOfBoundsException": "thrown when vector length does not match column dimension",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive double overload) ---
    return receiver_or_class.operate(args[0])  # assuming args[0] is a double array


def oracle_operate(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    nCols = receiver_or_class.getColumnDimension()  # get the number of columns


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if et == "java.lang.IllegalArgumentException" and len(args) > 0 and len(args[0]) != nCols:
            return "FAILING", "bug-signature exception for mismatched vector length", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the output length matches the expected row dimension
    # *** Manual Post Processing: failing conditions too strict
    # nRows = receiver_or_class.getRowDimension()  # get the number of rows
    # if len(ret) != nRows:
    #     return "FAILING", "output vector length does not match row dimension", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; if no exceptions and output length is correct, it's passing.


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

# Source: D:\Masterthesis\evorepair_extracted_tests_out1\Math_98\FailingTests.java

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
from java.util import Stack
from java.util import TimeZone
from org.apache.commons.math.linear import RealMatrix
from org.apache.commons.math.linear import RealMatrixImpl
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
# Test 26286
# --- translated method: test26286 ---
#doubleArray0 = JArray(JDouble)(6)(5)
doubleArray0 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray0[i] = JArray(JDouble)(5)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JDouble)(5)
realMatrix0 = realMatrixImpl0.scalarAdd(5532.415139874)
doubleArray1[0] = 5532.415139874
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrix0, doubleArray1)
__record_result__('test26286', 'FAILING', result)

# Test 931
# --- translated method: test931 ---
doubleArray0 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray0[i] = JArray(JDouble)(5)
doubleArray1 = JArray(JDouble)(5)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test931', 'FAILING', result)

RealMatrixImplClass = JClass("org.apache.commons.math.linear.RealMatrixImpl")


# Test 22308
# --- translated method: test22308 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[7] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test22308', 'FAILING', result)

# Test 22233
# --- translated method: test22233 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray0[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
doubleArray2[3] = JDouble(0)
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test22233', 'FAILING', result)

# Test 22101
# --- translated method: test22101 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray0[3] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
intArray0 = JArray(JInt)(5)
intArray0[0] = 1406
intArray0[1] = 4
intArray0[2] = 5
intArray0[3] = (-896)
intArray0[4] = (-4326)
# Get the private field 'permutation'
permutationField = RealMatrixImplClass.class_.getDeclaredField("permutation")
permutationField.setAccessible(True)
# Set it on the instance
permutationField.set(realMatrixImpl1, intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test22101', 'FAILING', result)

# Test 22020
# --- translated method: test22020 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = 0.0
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = 0.0
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = 0.0
doubleArray2[4] = (-316.2138687538371)
doubleArray2[5] = 0.0
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[6] = doubleArray0
doubleArray1[7] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test22020', 'FAILING', result)

# Test 22011
# --- translated method: test22011 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
realMatrix0 = realMatrixImpl0.getRowMatrix(0)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 0.0
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(4)
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test22011', 'FAILING', result)

# Test 21949
# --- translated method: test21949 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray0[3] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21949', 'FAILING', result)

# Test 21878
# --- translated method: test21878 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.0)
doubleArray0[0] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.0)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21878', 'FAILING', result)

# Test 21718
# --- translated method: test21718 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[7] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21718', 'FAILING', result)

# Test 21710
# --- translated method: test21710 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
doubleArray2[3] = JDouble(0)
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21710', 'FAILING', result)

# Test 21473
# --- translated method: test21473 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[6] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray0[4] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21473', 'FAILING', result)

# Test 21391
# --- translated method: test21391 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.023117732)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.023117732)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.023117732)
doubleArray2[5] = (-2001.023117732)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21391', 'FAILING', result)

# Test 21384
# --- translated method: test21384 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.023117732)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.023117732)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.023117732)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.023117732)
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21384', 'FAILING', result)

# Test 21365
# --- translated method: test21365 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-1737.0)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[6] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
boolean0 = realMatrixImpl0.isSingular()
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-1737.0)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-1737.0)
doubleArray2[5] = (-1737.0)
doubleArray2[6] = 2160.0225431175
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21365', 'FAILING', result)

# Test 21298
# --- translated method: test21298 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-1737.0)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-1737.0)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-1737.0)
doubleArray2[5] = (-1737.0)
doubleArray2[6] = 2160.0225431175
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21298', 'FAILING', result)

# Test 21165
# --- translated method: test21165 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21165', 'FAILING', result)

# Test 21094
# --- translated method: test21094 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[7] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
doubleArray2[3] = JDouble(0)
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test21094', 'FAILING', result)

# Test 20687
# --- translated method: test20687 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 0.0
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(4)
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test20687', 'FAILING', result)

# Test 20558
# --- translated method: test20558 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[6] = (-1737.0)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-1737.0)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-1737.0)
doubleArray2[5] = (-1737.0)
doubleArray2[6] = 2160.0225431175
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test20558', 'FAILING', result)

# Test 20206
# --- translated method: test20206 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.023117732)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.023117732)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.023117732)
doubleArray2[4] = 0.0
doubleArray2[5] = (-2001.023117732)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
doubleArray2[3] = JDouble(23)
intArray0[1] = 23
intArray0[2] = 23
intArray0[3] = 23
intArray0[4] = 23
intArray0[5] = 23
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test20206', 'FAILING', result)

# Test 19829
# --- translated method: test19829 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.0)
doubleArray0[3] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.0)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test19829', 'FAILING', result)

# Test 19808
# --- translated method: test19808 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[7] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test19808', 'FAILING', result)

# Test 19733
# --- translated method: test19733 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-1737.0)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-1737.0)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-1737.0)
doubleArray2[5] = (-1737.0)
doubleArray2[6] = 2160.0225431175
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test19733', 'FAILING', result)

# Test 19714
# --- translated method: test19714 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.023117732)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.023117732)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.023117732)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.023117732)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test19714', 'FAILING', result)

# Test 19568
# --- translated method: test19568 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[8] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[7] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test19568', 'FAILING', result)

# Test 19397
# --- translated method: test19397 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray0[3] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test19397', 'FAILING', result)

# Test 19080
# --- translated method: test19080 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test19080', 'FAILING', result)

# Test 19045
# --- translated method: test19045 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test19045', 'FAILING', result)

# Test 17915
# --- translated method: test17915 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test17915', 'FAILING', result)

# Test 16445
# --- translated method: test16445 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[7] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test16445', 'FAILING', result)

# Test 15722
# --- translated method: test15722 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArray(JDouble)(8)
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
doubleArray2[3] = (-2001.0231177319572)
doubleArray2[4] = 1.0
doubleArray2[5] = (-2001.0231177319572)
doubleArray2[6] = 2160.0225431175
doubleArray2[7] = (-5407.441208523695)
doubleArray1[4] = doubleArray2
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[7] = doubleArray0
doubleArray1[8] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray3[i] = JArray(JDouble)(9)
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test15722', 'FAILING', result)

# Test 31330
# --- translated method: test31330 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = (-5407.441208523695)
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl1, doubleArray1)
__record_result__('test31330', 'FAILING', result)

# Test 36532
# --- translated method: test36532 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = (-5407.441208523695)
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test36532', 'FAILING', result)

# Test 35722
# --- translated method: test35722 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = (-5407.441208523695)
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test35722', 'FAILING', result)

# Test 37083
# --- translated method: test37083 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = (-5407.441208523695)
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarAdd((-5407.441208523695))
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test37083', 'FAILING', result)

# Test 38964
# --- translated method: test38964 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarAdd((-5407.441208523695))
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test38964', 'FAILING', result)

# Test 37244
# --- translated method: test37244 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test37244', 'FAILING', result)

# Test 41957
# --- translated method: test41957 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test41957', 'FAILING', result)

# Test 864
# --- translated method: test864 ---
# doubleArray0 = JArray(JArray(JDouble))(5)
# for i in range(5):
#     doubleArray0[i] = JArray(JDouble)(5)
# doubleArray1 = JArray(JDouble)(9)
# doubleArray1[0] = 1.0
# doubleArray1[1] = 0.0
# doubleArray1[2] = (-1.0)
# doubleArray1[3] = 0.0
# doubleArray1[4] = 0.0
# doubleArray2 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray2)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray1)
# __record_result__('test864', 'FAILING', result)

# Test 16742
# --- translated method: test16742 ---
realMatrixImpl0 = RealMatrixImpl(27, 2)
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = JDouble(27)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test16742', 'FAILING', result)

# Test 16674
# --- translated method: test16674 ---
realMatrixImpl0 = RealMatrixImpl(5, 5)
realMatrix0 = realMatrixImpl0.copy()
realMatrix1 = realMatrixImpl0.copy()
double0 = realMatrix1.getDeterminant()
realMatrix2 = realMatrix0.copy()
realMatrixImpl1 = RealMatrixImpl(32, 4)
realMatrix3 = realMatrix0.copy()
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = JDouble(5)
doubleArray0[1] = JDouble(4)
doubleArray0[2] = 1166.9992
doubleArray0[3] = JDouble(32)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test16674', 'FAILING', result)

# Test 16643
# --- translated method: test16643 ---
realMatrixImpl0 = RealMatrixImpl(5, 5)
realMatrix0 = realMatrixImpl0.copy()
realMatrix1 = realMatrixImpl0.copy()
realMatrix2 = realMatrix0.copy()
realMatrixImpl1 = RealMatrixImpl(32, 4)
realMatrix3 = realMatrix0.copy()
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = JDouble(5)
doubleArray0[1] = JDouble(4)
doubleArray0[2] = 1166.9992
doubleArray0[3] = JDouble(32)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test16643', 'FAILING', result)

# Test 16640
# --- translated method: test16640 ---
realMatrixImpl0 = RealMatrixImpl(27, 2)
string0 = realMatrixImpl0.toString()
doubleArray0 = JArray(JDouble)(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test16640', 'FAILING', result)

# Test 16628
# --- translated method: test16628 ---
# doubleArray0 = JArray(JDouble)(5)
# doubleArray1 = JArray(JArray(JDouble))(16)
# for i in range(15):
#     doubleArray1[i] = JArray(JDouble)(5)
# doubleArray1[1] = doubleArray0
# realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test16628', 'FAILING', result)

# Test 16492
# --- translated method: test16492 ---
realMatrixImpl0 = RealMatrixImpl(50, 2)
doubleArray0 = JArray(JDouble)(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test16492', 'FAILING', result)

# Test 16425
# --- translated method: test16425 ---
realMatrixImpl0 = RealMatrixImpl(27, 2)
realMatrix0 = realMatrixImpl0.transpose()
doubleArray0 = JArray(JDouble)(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test16425', 'FAILING', result)

# Test 16176
# --- translated method: test16176 ---
doubleArray0 = JArray(JDouble)(8)
realMatrixImpl0 = RealMatrixImpl(1754, 1754)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl1.copy()
doubleArray1 = realMatrix0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrix0, doubleArray1)
__record_result__('test16176', 'FAILING', result)

# Test 16145
# --- translated method: test16145 ---
realMatrixImpl0 = RealMatrixImpl(77, 2)
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = JDouble(77)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test16145', 'FAILING', result)

# Test 16033
# --- translated method: test16033 ---
# realMatrixImpl0 = RealMatrixImpl(27, 2)
# doubleArray0 = JArray(JArray(JDouble))(3)
# for i in range(3):
#     doubleArray0[i] = JArray(JDouble)(4)
# doubleArray1 = JArray(JDouble)(5)
# doubleArray1[0] = JDouble(2)
# doubleArray1[1] = 3251.0375
# doubleArray1[2] = JDouble(27)
# doubleArray1[3] = 1.0E-11
# doubleArray1[4] = 1577.8064301
# doubleArray0[0] = doubleArray1
# doubleArray2 = JArray(JDouble)(7)
# doubleArray2[0] = 1577.8064301
# doubleArray2[1] = 1577.8064301
# doubleArray2[2] = 3251.0375
# doubleArray2[3] = 1577.8064301
# doubleArray2[4] = JDouble(2)
# doubleArray2[5] = 1577.8064301
# doubleArray2[6] = 3251.0375
# doubleArray0[1] = doubleArray2
# doubleArray3 = JArray(JDouble)(7)
# doubleArray3[0] = JDouble(2)
# doubleArray3[1] = 1.0E-11
# doubleArray3[2] = 1577.8064301
# doubleArray3[3] = JDouble(2)
# doubleArray3[4] = 1.0E-11
# doubleArray3[5] = 1577.8064301
# doubleArray3[6] = 1.0E-11
# doubleArray0[2] = doubleArray3
# realMatrixImpl0.lu = doubleArray0
# doubleArray4 = JArray(JDouble)(2)
# doubleArray4[0] = JDouble(2)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray4)
# __record_result__('test16033', 'FAILING', result)

# Test 7578
# --- translated method: test7578 ---
doubleArray0 = JArray(JDouble)(8)
realMatrixImpl0 = RealMatrixImpl(1742, 1742)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl1.copy()
doubleArray1 = realMatrix0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrix0, doubleArray1)
__record_result__('test7578', 'FAILING', result)

# Test 8815
# --- translated method: test8815 ---
realMatrixImpl0 = RealMatrixImpl(32, 2)
realMatrix0 = realMatrixImpl0.copy()
doubleArray0 = JArray(JDouble)(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrix0, doubleArray0)
__record_result__('test8815', 'FAILING', result)

# Test 14686
# --- translated method: test14686 ---
realMatrixImpl0 = RealMatrixImpl(27, 2)
doubleArray0 = JArray(JDouble)(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test14686', 'FAILING', result)

# Test 16638
# --- translated method: test16638 ---
realMatrixImpl0 = RealMatrixImpl(8, 2)
doubleArray0 = JArray(JDouble)(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test16638', 'FAILING', result)

# Test 16506
# --- translated method: test16506 ---
realMatrixImpl0 = RealMatrixImpl(35, 2)
doubleArray0 = JArray(JDouble)(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test16506', 'FAILING', result)

# Test 16664
# --- translated method: test16664 ---
realMatrixImpl0 = RealMatrixImpl(23, 2)
doubleArray0 = JArray(JDouble)(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test16664', 'FAILING', result)

# Test 3993
# --- translated method: test3993 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3993', 'FAILING', result)

# Test 3
# --- translated method: test3 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 103135
# --- translated method: test103135 ---
doubleArray0 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray0[i] = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[0])
__record_result__('test103135', 'FAILING', result)

# Test 92042
# --- translated method: test92042 ---
# doubleArray0 = JArray(JDouble)(2)[1]
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0[1])
# __record_result__('test92042', 'FAILING', result)

# Test 873
# --- translated method: test873 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = 2818.0526705783
doubleArray0[1] = 261.8501
doubleArray0[2] = 520.216878
doubleArray0[3] = 0.0
doubleArray0[4] = 0.0
doubleArray0[5] = 0.0
doubleArray0[6] = 1.0E-11
doubleArray1 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray1[i] = JArray(JDouble)(0)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
doubleArray1[7] = doubleArray0
doubleArray1[8] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test873', 'FAILING', result)

# Test 3
# --- translated method: test3_dup1 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 119030
# --- translated method: test119030 ---
doubleArray0 = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JDouble)(1)
doubleArray1[0] = 1.0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test119030', 'FAILING', result)

# Test 119015
# --- translated method: test119015 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray1[i] = JArray(JDouble)(6)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray2 = JArray(JDouble)(1)
doubleArray2[0] = Double.NaN
doubleArray1[2] = doubleArray2
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
realMatrixImpl2 = realMatrixImpl0.subtract(realMatrixImpl1)
int0 = realMatrixImpl2.hashCode()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test119015', 'FAILING', result)

# Test 118961
# --- translated method: test118961 ---
doubleArray0 = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JDouble)(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test118961', 'FAILING', result)

# Test 1637
# --- translated method: test1637 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JArray(JDouble))(3)
for i in range(3):
    doubleArray1[i] = JArray(JDouble)(9)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1637', 'FAILING', result)

# # Test 3
# # --- translated method: test3_dup2 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 119156
# --- translated method: test119156 ---
doubleArray0 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray0[i] = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0[0])
realMatrix0 = realMatrixImpl0.scalarMultiply((-4.9E-324))
doubleArray1 = JArray(JDouble)(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test119156', 'FAILING', result)

# Test 1581
# --- translated method: test1581 ---
doubleArray0 = JArray(JDouble)(0)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray1[i] = JArray(JDouble)(9)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1581', 'FAILING', result)

# # Test 3
# # --- translated method: test3_dup3 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 120164
# --- translated method: test120164 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test120164', 'FAILING', result)

# # Test 3
# # --- translated method: test3_dup4 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 126902
# --- translated method: test126902 ---
doubleArray0 = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JDouble)(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test126902', 'FAILING', result)

# Test 880
# --- translated method: test880 ---
doubleArray0 = JArray(JDouble)(0)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test880', 'FAILING', result)

# # Test 3
# # --- translated method: test3_dup5 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 116505
# --- translated method: test116505 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
realMatrixImpl2 = realMatrixImpl0.add(realMatrixImpl1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test116505', 'FAILING', result)

# Test 3
# --- translated method: test3_dup6 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 98037
# --- translated method: test98037 ---
doubleArray0 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray0[i] = JArray(JDouble)(3)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[1])
__record_result__('test98037', 'FAILING', result)

# Test 113225
# --- translated method: test113225 ---
doubleArray0 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray0[i] = JArray(JDouble)(6)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[1])
__record_result__('test113225', 'FAILING', result)

# Test 3
# --- translated method: test3_dup7 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 114223
# --- translated method: test114223 ---
doubleArray0 = JArray(JArray(JDouble))(8)
for i in range(8):
    doubleArray0[i] = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[7])
__record_result__('test114223', 'FAILING', result)

# Test 117818
# --- translated method: test117818 ---
doubleArray0 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray0[i] = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[1])
__record_result__('test117818', 'FAILING', result)

# Test 3
# --- translated method: test3_dup8 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 114062
# --- translated method: test114062 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(2)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test114062', 'FAILING', result)

# Test 111466
# --- translated method: test111466 ---
doubleArray0 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray0[i] = JArray(JDouble)(4)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[2])
__record_result__('test111466', 'FAILING', result)

# Test 3
# --- translated method: test3_dup9 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 122615
# --- translated method: test122615 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test122615', 'FAILING', result)

# Test 3
# --- translated method: test3_dup10 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 115499
# --- translated method: test115499 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JDouble)(10)
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl0.transpose()
realMatrix1 = realMatrixImpl0.preMultiply(realMatrix0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test115499', 'FAILING', result)

# Test 113461
# --- translated method: test113461 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test113461', 'FAILING', result)

# Test 3
# --- translated method: test3_dup11 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 112067
# --- translated method: test112067 ---
doubleArray0 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray0[i] = JArray(JDouble)(4)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply(2138.5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[4])
__record_result__('test112067', 'FAILING', result)

# Test 109358
# --- translated method: test109358 ---
doubleArray0 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray0[i] = JArray(JDouble)(5)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[5])
__record_result__('test109358', 'FAILING', result)

# Test 102437
# --- translated method: test102437 ---
doubleArray0 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray0[i] = JArray(JDouble)(4)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[4])
__record_result__('test102437', 'FAILING', result)

# Test 3
# --- translated method: test3_dup12 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 114849
# --- translated method: test114849 ---
doubleArray0 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray0[i] = JArray(JDouble)(4)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[0])
__record_result__('test114849', 'FAILING', result)

# Test 3
# --- translated method: test3_dup13 ---
# doubleArray0 = JArray(JDouble)(0)
# realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_operate(realMatrixImpl0, doubleArray0)
# __record_result__('test3', 'FAILING', result)

# Test 126244
# --- translated method: test126244 ---
doubleArray0 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray0[i] = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0, False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0[3])
__record_result__('test126244', 'FAILING', result)

# Test 122373
# --- translated method: test122373 ---
doubleArray0 = JArray(JDouble)(4)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test122373', 'FAILING', result)

# Test 122447
# --- translated method: test122447 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JDouble)(3)
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test122447', 'FAILING', result)
