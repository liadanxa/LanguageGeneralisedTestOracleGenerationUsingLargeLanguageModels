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

# Source: D:\Masterthesis\evorepair_extracted_tests_out1\Math_98\PassingTests.java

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
RealMatrixImplClass = JClass("org.apache.commons.math.linear.RealMatrixImpl")

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 3949
# --- translated method: test3949 ---
realMatrixImpl0 = RealMatrixImpl(588, 588)
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = JDouble(588)
doubleArray0[1] = JDouble(588)
doubleArray0[2] = JDouble(588)
doubleArray0[3] = (-2113.8783128014416)
doubleArray0[4] = JDouble(588)
doubleArray0[5] = JDouble(588)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(1)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = JArray(JDouble)(6)
doubleArray2[0] = (-1278.7804345412742)
doubleArray2[1] = (-1278.7804345412742)
doubleArray2[2] = JDouble(588)
doubleArray2[3] = (-2113.8783128014416)
doubleArray2[1] = (-2113.8783128014416)
int0 = realMatrixImpl1.hashCode()
doubleArray2[5] = 1619.25399088892
result = oracle_operate(realMatrixImpl1, doubleArray2)
__record_result__('test3949', 'PASSING', result)

# Test 3377
# --- translated method: test3377 ---
realMatrixImpl0 = RealMatrixImpl(588, 588)
doubleArray0 = JArray(JDouble)(19)
doubleArray0[0] = JDouble(588)
doubleArray0[1] = JDouble(588)
doubleArray0[4] = JDouble(588)
doubleArray0[5] = JDouble(588)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(1)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
int0 = realMatrixImpl1.hashCode()
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test3377', 'PASSING', result)

# Test 2550
# --- translated method: test2550 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArray(JDouble)(6)
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(9)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test2550', 'PASSING', result)

# Test 1335
# --- translated method: test1335 ---
int0 = 588
realMatrixImpl0 = RealMatrixImpl(588, 588)
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = JDouble(588)
doubleArray0[1] = JDouble(588)
doubleArray0[2] = JDouble(588)
doubleArray0[3] = (-2113.8783128014416)
doubleArray0[4] = (-1278.7804345412742)
doubleArray0[5] = JDouble(588)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(1)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test1335', 'PASSING', result)

# Test 2873
# --- translated method: test2873 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-2038.79)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.getRowMatrix(0)
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
intArray0[6] = 0
realMatrix1 = realMatrix0.getSubMatrix(intArray0, intArray0)
realMatrix2 = realMatrixImpl0.multiply(realMatrix0)
doubleArray1 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2873', 'PASSING', result)

# Test 1875
# --- translated method: test1875 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArray(JDouble)(1)
double0 = 330.9
double1 = 1403.2
double2 = 1137.86319843
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test1875', 'PASSING', result)

# Test 6984
# --- translated method: test6984 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(5)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
realMatrix0 = realMatrixImpl0.copy()
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test6984', 'PASSING', result)

# Test 833
# --- translated method: test833 ---
doubleArray0 = JArray(JArray(JDouble))(3)
for i in range(3):
    doubleArray0[i] = JArray(JDouble)(5)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0[1])
__record_result__('test833', 'PASSING', result)

# Test 108128
# --- translated method: test108128 ---
doubleArray0 = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test108128', 'PASSING', result)

# Test 2856
# --- translated method: test2856 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 1.0E-11
doubleArray0[1] = (-3618.6460985758)
doubleArray0[2] = (-3618.6460985758)
doubleArray0[3] = 4.9E-324
doubleArray0[4] = 0.0
doubleArray1 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray1[i] = JArray(JDouble)(8)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2856', 'PASSING', result)

# Test 2072
# --- translated method: test2072 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(7)
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2072', 'PASSING', result)

# Test 2993
# --- translated method: test2993 ---
doubleArray0 = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2993', 'PASSING', result)

# Test 1540
# --- translated method: test1540 ---
doubleArray0 = JArray(JDouble)(13)
doubleArray1 = JArray(JArray(JDouble))(3)
for i in range(3):
    doubleArray1[i] = JArray(JDouble)(2)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
realMatrix0 = realMatrixImpl0.scalarAdd(10.0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1540', 'PASSING', result)

# Test 1187
# --- translated method: test1187 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray0[0] = (-1272.3678274040312)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(4)
int0 = 7
double0 = realMatrixImpl0.getTrace()
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1187', 'PASSING', result)

# Test 2352
# --- translated method: test2352 ---
doubleArray0 = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2352', 'PASSING', result)

# Test 2439
# --- translated method: test2439 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 1120.0415835170859
doubleArray0[1] = 1120.0415835170859
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(9)
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2439', 'PASSING', result)

# Test 1790
# --- translated method: test1790 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray1 = JArray(JDouble)(4)
doubleArray1[0] = 4768.0
doubleArray1[1] = 4768.0
doubleArray1[2] = (-1393.36485265588)
doubleArray1[3] = 2.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray2 = JArray(JDouble)(1)
doubleArray2[0] = 2.0
result = oracle_operate(realMatrixImpl0, doubleArray2)
__record_result__('test1790', 'PASSING', result)

# Test 839
# --- translated method: test839 ---
doubleArray0 = JArray(JDouble)(9)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.transpose()
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(9)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray2 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray2[i] = JArray(JDouble)(9)
realMatrixImpl1 = RealMatrixImpl(doubleArray2)
realMatrix1 = realMatrixImpl1.scalarMultiply((-1.0))
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test839', 'PASSING', result)

# Test 107
# --- translated method: test107 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 1.0E-11
doubleArray0[1] = 0.0
doubleArray0[2] = (-1.0)
doubleArray0[3] = 1.0
doubleArray0[4] = 0.0
doubleArray0[5] = 3804.2090465
doubleArray0[6] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.transpose()
doubleArray1 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
doubleArray2 = JArray(JDouble)(9)
doubleArray2[0] = 1.0E-11
doubleArray2[1] = 0.0
doubleArray2[2] = 0.0
doubleArray2[3] = (-1.0)
doubleArray2[4] = 1.0
doubleArray2[5] = 0.0
doubleArray2[6] = 0.0
doubleArray2[7] = 0.0
doubleArray2[8] = 0.0
doubleArray1[1] = doubleArray2
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
realMatrix1 = realMatrix0.scalarMultiply(3804.2090465)
result = oracle_operate(realMatrix0, doubleArray0)
__record_result__('test107', 'PASSING', result)

# Test 1170
# --- translated method: test1170 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArray(JDouble)(1)
doubleArray0[0] = 7.911360232578943
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test1170', 'PASSING', result)

# Test 4581
# --- translated method: test4581 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = 1.0E-11
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(1)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl3 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl3, doubleArray0)
__record_result__('test4581', 'PASSING', result)

# Test 2264
# --- translated method: test2264 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 0.0
doubleArray0[1] = 0.0
realMatrixImpl0 = RealMatrixImpl(4, 4)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2264', 'PASSING', result)

# Test 1828
# --- translated method: test1828 ---
doubleArray0 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray0[i] = JArray(JDouble)(7)
doubleArray1 = JArray(JDouble)(4)
doubleArray1[0] = 0.0
doubleArray1[1] = 702.37623
doubleArray1[2] = 1.0
doubleArray1[3] = 0.0
doubleArray0[0] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test1828', 'PASSING', result)

# Test 1317
# --- translated method: test1317 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray1 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray1[i] = JArray(JDouble)(7)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1317', 'PASSING', result)

# Test 99
# --- translated method: test99 ---
doubleArray0 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray0[i] = JArray(JDouble)(7)
doubleArray1 = JArray(JDouble)(4)
doubleArray1[0] = 0.0
doubleArray1[1] = 702.37623
doubleArray1[2] = 1.0
doubleArray1[3] = 0.0
doubleArray0[0] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test99', 'PASSING', result)

# Test 1460
# --- translated method: test1460 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 641.0200980203169
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(0)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1460', 'PASSING', result)

# Test 65
# --- translated method: test65 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 3147.1542159
doubleArray0[1] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(7)
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1, False)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test65', 'PASSING', result)

# Test 726
# --- translated method: test726 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = JDouble((-2702))
doubleArray0[1] = JDouble((-2702))
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(9)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test726', 'PASSING', result)

# Test 1951
# --- translated method: test1951 ---
doubleArray0 = JArray(JDouble)(9)
doubleArray0[0] = (-1297.302932135194)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
boolean0 = realMatrixImpl0.isSingular()
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test1951', 'PASSING', result)

# Test 3681
# --- translated method: test3681 ---
doubleArray0 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray0[i] = JArray(JDouble)(5)
doubleArray1 = JArray(JDouble)(1)
doubleArray1[0] = (-499.5)
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrixImpl1 = RealMatrixImpl(doubleArray0, True)
int0 = realMatrixImpl1.getRowDimension()
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test3681', 'PASSING', result)

# Test 2416
# --- translated method: test2416 ---
doubleArray0 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray0[i] = JArray(JDouble)(3)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0[0])
__record_result__('test2416', 'PASSING', result)

# Test 1043
# --- translated method: test1043 ---
doubleArray0 = JArray(JArray(JDouble))(8)
for i in range(8):
    doubleArray0[i] = JArray(JDouble)(6)
doubleArray1 = JArray(JDouble)(4)
doubleArray1[0] = 0.0
doubleArray1[1] = 0.0
doubleArray1[2] = (-140.02738621067)
doubleArray1[3] = 0.0
doubleArray0[0] = doubleArray1
doubleArray2 = JArray(JDouble)(5)
doubleArray2[0] = 0.0
doubleArray2[1] = (-140.02738621067)
doubleArray2[2] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl0.transpose()
int0 = 4
realMatrixImpl1 = RealMatrixImpl(4, 4)
result = oracle_operate(realMatrixImpl1, doubleArray1)
__record_result__('test1043', 'PASSING', result)

# Test 2189
# --- translated method: test2189 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = 3148.741
doubleArray0[1] = 3148.741
doubleArray0[2] = (-609.0860816881882)
doubleArray0[3] = 1.0
doubleArray0[4] = (-1.0)
doubleArray1 = JArray(JArray(JDouble))(3)
for i in range(3):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2189', 'PASSING', result)

# Test 4473
# --- translated method: test4473 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 1.0E-11
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = (-1.0)
doubleArray1 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test4473', 'PASSING', result)

# Test 3297
# --- translated method: test3297 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 1.0E-11
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(8)
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test3297', 'PASSING', result)

# Test 2806
# --- translated method: test2806 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 1.0E-11
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = (-1.0)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray2 = JArray(JDouble)(1)
doubleArray2[0] = 0.0
doubleArray1[0] = doubleArray2
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray2)
__record_result__('test2806', 'PASSING', result)

# Test 2262
# --- translated method: test2262 ---
doubleArray0 = JArray(JDouble)(7)
double0 = 0.0
doubleArray0[0] = 0.0
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(9)
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2262', 'PASSING', result)

# Test 2165
# --- translated method: test2165 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-1.0)
doubleArray0[1] = 1.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(2)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2165', 'PASSING', result)

# Test 1852
# --- translated method: test1852 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-1.0)
doubleArray0[1] = 1.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1852', 'PASSING', result)

# Test 117719
# --- translated method: test117719 ---
doubleArray0 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray0[i] = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0, True)
realMatrixImpl1 = RealMatrixImpl(doubleArray0, True)
doubleArray1 = JArray(JDouble)(2)
doubleArray1[0] = 0.0
doubleArray1[0] = 0.0
doubleArray2 = realMatrixImpl1.operate(doubleArray1)
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl2, doubleArray1)
__record_result__('test117719', 'PASSING', result)

# Test 1072
# --- translated method: test1072 ---
doubleArray0 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray0[i] = JArray(JDouble)(2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0, True)
realMatrixImpl1 = RealMatrixImpl(doubleArray0, True)
doubleArray1 = JArray(JDouble)(2)
doubleArray1[0] = 0.0
doubleArray1[1] = 0.0
doubleArray2 = realMatrixImpl1.operate(doubleArray1)
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl2, doubleArray1)
__record_result__('test1072', 'PASSING', result)

# Test 4157
# --- translated method: test4157 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray1[i] = JArray(JDouble)(1)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
doubleArray3 = JArray(JDouble)(6)
doubleArray4 = JArray(JArray(JDouble))(9)
for i in range(9):
    doubleArray4[i] = JArray(JDouble)(4)
doubleArray4[0] = doubleArray2
doubleArray4[1] = doubleArray2
doubleArray4[2] = doubleArray0
doubleArray4[3] = doubleArray2
doubleArray4[5] = doubleArray3
result = oracle_operate(realMatrixImpl0, doubleArray2)
__record_result__('test4157', 'PASSING', result)

# Test 1791
# --- translated method: test1791 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray1[i] = JArray(JDouble)(1)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1791', 'PASSING', result)

# Test 6359
# --- translated method: test6359 ---
doubleArray0 = JArray(JDouble)(13)
doubleArray0[7] = (-1191.21785)
realMatrixImpl0 = RealMatrixImpl()
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(0)
doubleArray1[0] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test6359', 'PASSING', result)

# Test 4484
# --- translated method: test4484 ---
doubleArray0 = JArray(JDouble)(4)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray1[i] = JArray(JDouble)(2)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test4484', 'PASSING', result)

# Test 1926
# --- translated method: test1926 ---
doubleArray0 = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply(Double.POSITIVE_INFINITY)
double0 = realMatrixImpl0.getTrace()
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1926', 'PASSING', result)

# Test 1847
# --- translated method: test1847 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(9)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
realMatrix0 = realMatrixImpl0.scalarMultiply(2290.915177)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1847', 'PASSING', result)

# Test 1156
# --- translated method: test1156 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[1] = 0.0
doubleArray1 = JArray(JArray(JDouble))(3)
for i in range(3):
    doubleArray1[i] = JArray(JDouble)(9)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
realMatrix0 = realMatrixImpl0.transpose()
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1156', 'PASSING', result)

# Test 1801
# --- translated method: test1801 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
doubleArray1 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray1[i] = JArray(JDouble)(0)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1801', 'PASSING', result)

# Test 1641
# --- translated method: test1641 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(0)
doubleArray2 = JArray(JDouble)(7)
doubleArray2[0] = (-3409.989792811)
doubleArray2[1] = (-2466.92)
doubleArray2[2] = 3254.8
doubleArray2[3] = 2519203.8400000003
doubleArray2[4] = 1.0
doubleArray2[5] = 569.0
doubleArray2[6] = (-917.4521992854)
doubleArray1[0] = doubleArray2
realMatrixImpl1 = RealMatrixImpl(doubleArray1, True)
result = oracle_operate(realMatrixImpl1, doubleArray2)
__record_result__('test1641', 'PASSING', result)

# Test 2934
# --- translated method: test2934 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JDouble)(6)
doubleArray1[0] = 0.0
realMatrix0 = realMatrixImpl0.scalarMultiply((-1587.2))
realMatrix1 = realMatrix0.transpose()
realMatrix2 = realMatrix1.scalarMultiply(0.0)
doubleArray1[2] = (-513.82113683636)
result = oracle_operate(realMatrix1, doubleArray0)
__record_result__('test2934', 'PASSING', result)

# Test 2146
# --- translated method: test2146 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray1[i] = JArray(JDouble)(7)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
string0 = realMatrixImpl0.toString()
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test2146', 'PASSING', result)

# Test 8489
# --- translated method: test8489 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
doubleArray2 = JArray(JDouble)(6)
doubleArray2[0] = 0.0
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test8489', 'PASSING', result)

# Test 7595
# --- translated method: test7595 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
realMatrix0 = realMatrixImpl0.scalarMultiply((-1.0))
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
result = oracle_operate(realMatrix0, doubleArray2)
__record_result__('test7595', 'PASSING', result)

# Test 1395
# --- translated method: test1395 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = (-2689.94902)
doubleArray0[1] = 1718.8590775
doubleArray0[2] = 0.0
doubleArray1 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray1[i] = JArray(JDouble)(1)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
boolean0 = realMatrixImpl0.isSingular()
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1395', 'PASSING', result)

# Test 7257
# --- translated method: test7257 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(8)
for i in range(8):
    doubleArray1[i] = JArray(JDouble)(0)
doubleArray2 = JArray(JDouble)(6)
doubleArray2[0] = 0.0
realMatrix0 = realMatrixImpl0.scalarMultiply((-1587.2))
doubleArray2[2] = (-513.82113683636)
doubleArray2[3] = (-513.82113683636)
doubleArray1[0] = doubleArray2
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray3 = JArray(JDouble)(8)
doubleArray3[0] = (-513.82113683636)
realMatrixImpl1 = JObject(realMatrixImpl0.transpose(), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
doubleArray3[1] = (-1587.2)
doubleArray3[2] = (-513.82113683636)
doubleArray0[3] = (-513.82113683636)
doubleArray3[4] = (-1587.2)
result = oracle_operate(realMatrixImpl1, doubleArray2)
__record_result__('test7257', 'PASSING', result)

# Test 7199
# --- translated method: test7199 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(0)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
realMatrixImpl1 = JObject(realMatrixImpl0.scalarMultiply(0.0), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
boolean0 = realMatrixImpl1.isSingular()
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test7199', 'PASSING', result)

# Test 7066
# --- translated method: test7066 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
realMatrix0 = realMatrixImpl0.scalarMultiply((-513.82113683636))
realMatrix1 = realMatrixImpl0.scalarAdd((-513.82113683636))
realMatrix2 = realMatrixImpl0.scalarMultiply(0.0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test7066', 'PASSING', result)

# Test 599
# --- translated method: test599 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl0.scalarMultiply((-533.77946))
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test599', 'PASSING', result)

# Test 6179
# --- translated method: test6179 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[5] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(5)
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test6179', 'PASSING', result)

# Test 6029
# --- translated method: test6029 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(5)
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test6029', 'PASSING', result)

# Test 7432
# --- translated method: test7432 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[2] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(5)
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)
realMatrix0 = realMatrixImpl1.scalarMultiply(815536.9083866706)
result = oracle_operate(realMatrixImpl1, doubleArray2)
__record_result__('test7432', 'PASSING', result)

# Test 4022
# --- translated method: test4022 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(5)
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)
realMatrix0 = realMatrixImpl1.scalarMultiply(815536.9083866706)
result = oracle_operate(realMatrixImpl1, doubleArray2)
__record_result__('test4022', 'PASSING', result)

# Test 1108
# --- translated method: test1108 ---
doubleArray0 = JArray(JDouble)(10)
doubleArray0[0] = (-1191.21785)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(5)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
string0 = realMatrixImpl0.toString()
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1108', 'PASSING', result)

# Test 6884
# --- translated method: test6884 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(0)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test6884', 'PASSING', result)

# Test 7930
# --- translated method: test7930 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(0)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test7930', 'PASSING', result)

# Test 9736
# --- translated method: test9736 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = (-513.82113683636)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
int0 = realMatrixImpl0.hashCode()
doubleArray1 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray1[i] = JArray(JDouble)(6)
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1, True)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test9736', 'PASSING', result)

# Test 9656
# --- translated method: test9656 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = (-513.82113683636)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
int0 = realMatrixImpl0.hashCode()
doubleArray1 = JArray(JArray(JDouble))(5)
for i in range(5):
    doubleArray1[i] = JArray(JDouble)(6)
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1, True)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test9656', 'PASSING', result)

# Test 931
# --- translated method: test931_dup1 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(4)
for i in range(4):
    doubleArray1[i] = JArray(JDouble)(5)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test931', 'PASSING', result)

# Test 5688
# --- translated method: test5688 ---
doubleArray0 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray0[i] = JArray(JDouble)(8)
doubleArray1 = JArray(JDouble)(7)
doubleArray1[0] = (-435.903005286)
doubleArray1[1] = 2.0
doubleArray1[2] = 2519203.8400000003
doubleArray1[3] = (-3243.20059932)
doubleArray1[4] = Double.NEGATIVE_INFINITY
doubleArray1[5] = 1.0E-11
doubleArray1[6] = 136.7627683299
doubleArray0[0] = doubleArray1
doubleArray2 = JArray(JDouble)(7)
doubleArray2[0] = (-435.903005286)
doubleArray2[1] = 1.0E-11
doubleArray2[2] = 2.0
doubleArray2[3] = 1.0E-11
doubleArray2[4] = (-3243.20059932)
doubleArray2[5] = 2.0
doubleArray2[6] = 0.0
doubleArray0[1] = doubleArray2
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.copy()
realMatrix1 = realMatrixImpl0.add(realMatrix0)
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test5688', 'PASSING', result)

# Test 1203
# --- translated method: test1203 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(3)
for i in range(3):
    doubleArray1[i] = JArray(JDouble)(8)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
int0 = realMatrixImpl0.hashCode()
int1 = realMatrixImpl0.hashCode()
realMatrix0 = realMatrixImpl0.scalarMultiply(1.0E-11)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1203', 'PASSING', result)

# Test 39
# --- translated method: test39 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2002.3)
doubleArray1 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0.setSubMatrix(doubleArray1, 0, 0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test39', 'PASSING', result)

# Test 5579
# --- translated method: test5579 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrixImpl1 = RealMatrixImpl()
doubleArray1 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
realMatrixImpl2 = RealMatrixImpl(doubleArray1, False)
realMatrix0 = realMatrixImpl0.scalarMultiply((-2127.49))
realMatrixImpl3 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl3, doubleArray0)
__record_result__('test5579', 'PASSING', result)

# Test 5537
# --- translated method: test5537 ---
doubleArray0 = JArray(JDouble)(10)
doubleArray0[0] = (-1191.21785)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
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
realMatrixImpl2 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl2.scalarMultiply((-1191.21785))
result = oracle_operate(realMatrix0, doubleArray0)
__record_result__('test5537', 'PASSING', result)

# Test 6794
# --- translated method: test6794 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(1)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.preMultiply(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test6794', 'PASSING', result)

# Test 59
# --- translated method: test59 ---
doubleArray0 = JArray(JDouble)(1)
double0 = 0.0
doubleArray0[0] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
double1 = realMatrixImpl0.getTrace()
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test59', 'PASSING', result)

# Test 6840
# --- translated method: test6840 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArray(JArray(JDouble))(3)
for i in range(3):
    doubleArray1[i] = JArray(JDouble)(4)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
boolean0 = realMatrixImpl0.isSingular()
realMatrix0 = realMatrixImpl0.scalarMultiply((-513.82113683636))
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
intArray0 = JArray(JInt)(8)
intArray0[0] = 4996
intArray0[1] = 4987
intArray0[2] = 4987
intArray0[3] = 3687
intArray0[6] = 4991
result = oracle_operate(realMatrix0, doubleArray0)
__record_result__('test6840', 'PASSING', result)

# Test 85
# --- translated method: test85 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray0[0] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply(1307.9)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test85', 'PASSING', result)

# Test 6815
# --- translated method: test6815 ---
doubleArray0 = JArray(JArray(JDouble))(3)
for i in range(3):
    doubleArray0[i] = JArray(JDouble)(3)
realMatrixImpl0 = RealMatrixImpl(doubleArray0, True)
result = oracle_operate(realMatrixImpl0, doubleArray0[1])
__record_result__('test6815', 'PASSING', result)

# Test 803
# --- translated method: test803 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(8)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray2 = JArray(JDouble)(6)
doubleArray2[0] = 10.0
doubleArray2[1] = 1.0E-11
doubleArray2[2] = 0.5
doubleArray2[3] = (-3192.5340104922)
doubleArray2[4] = 896.957244654
doubleArray2[5] = (-4.9E-324)
doubleArray1[5] = doubleArray2
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
realMatrix0 = realMatrixImpl0.scalarMultiply((-1587.2))
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test803', 'PASSING', result)

# Test 1655
# --- translated method: test1655 ---
doubleArray0 = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply(0.0)
realMatrixImpl1 = realMatrixImpl0.add(realMatrixImpl0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1655', 'PASSING', result)

# Test 1090
# --- translated method: test1090 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(2)
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl0.scalarMultiply((-513.82113683636))
realMatrixImpl1 = RealMatrixImpl(doubleArray1, True)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test1090', 'PASSING', result)

# Test 278
# --- translated method: test278 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArray(JDouble)(5)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(5)
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test278', 'PASSING', result)

# Test 81
# --- translated method: test81 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray0[0] = (-1.0)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.copy()
realMatrix1 = realMatrixImpl0.preMultiply(realMatrix0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test81', 'PASSING', result)

# Test 5713
# --- translated method: test5713 ---
doubleArray0 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray0[i] = JArray(JDouble)(5)
doubleArray1 = JArray(JDouble)(2)
doubleArray1[0] = 0.0
doubleArray1[1] = (-230.85075935497593)
doubleArray0[0] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply((-3196.68462641))
realMatrix1 = realMatrixImpl0.add(JObject(realMatrixImpl0, JClass("org.apache.commons.math.linear.RealMatrix")))
doubleArray2 = realMatrixImpl0.operate(doubleArray1)
int0 = realMatrixImpl0.getColumnDimension()
result = oracle_operate(realMatrix1, doubleArray1)
__record_result__('test5713', 'PASSING', result)

# Test 4633
# --- translated method: test4633 ---
doubleArray0 = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarAdd(0.0)
realMatrix1 = realMatrixImpl0.scalarMultiply(2519203.8400000003)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test4633', 'PASSING', result)

# Test 1746
# --- translated method: test1746 ---
doubleArray0 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray0[i] = JArray(JDouble)(5)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply((-3196.68462641))
realMatrix1 = realMatrixImpl0.subtract(realMatrix0)
realMatrixImpl1 = JObject(realMatrixImpl0.add(realMatrix1), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
realMatrixImpl2 = realMatrixImpl1.add(realMatrixImpl0)
int0 = realMatrixImpl0.getColumnDimension()
result = oracle_operate(realMatrixImpl1, doubleArray0[0])
__record_result__('test1746', 'PASSING', result)

# Test 15171
# --- translated method: test15171 ---
realMatrixImpl0 = RealMatrixImpl(303, 303)
doubleArray0 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray0[i] = JArray(JDouble)(3)
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray0)
realMatrixImpl1 = RealMatrixImpl(303, 303)
double0 = realMatrixImpl1.getTrace()
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JDouble)(3)
doubleArray1[1] = JDouble(303)
doubleArray1[2] = (-200.7668)
doubleArray2 = realMatrixImpl2.operate(doubleArray1)
realMatrixImpl3 = RealMatrixImpl(doubleArray0)
doubleArray3 = realMatrixImpl3.operate(doubleArray2)
object0 = Object()
result = oracle_operate(realMatrixImpl0, doubleArray0[0])
__record_result__('test15171', 'PASSING', result)

# Test 6827
# --- translated method: test6827 ---
realMatrixImpl0 = RealMatrixImpl(303, 303)
doubleArray0 = JArray(JDouble)(16)
doubleArray0[0] = JDouble(303)
doubleArray1 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
# Get the private field 'data'
dataField = RealMatrixImplClass.class_.getDeclaredField("data")
dataField.setAccessible(True)
# Set it on the instance
dataField.set(realMatrixImpl0, doubleArray1)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test6827', 'PASSING', result)

# Test 4549
# --- translated method: test4549 ---
doubleArray0 = JArray(JDouble)(8)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArray(JArray(JDouble))(6)
for i in range(6):
    doubleArray1[i] = JArray(JDouble)(6)
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
result = oracle_operate(realMatrixImpl1, doubleArray0)
__record_result__('test4549', 'PASSING', result)

# Test 3535
# --- translated method: test3535 ---
doubleArray0 = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.copy()
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrix0.operate(doubleArray0)
result = oracle_operate(realMatrixImpl2, doubleArray0)
__record_result__('test3535', 'PASSING', result)

# Test 3237
# --- translated method: test3237 ---
doubleArray0 = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.copy()
doubleArray1 = realMatrixImpl0.operate(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = JArray(JArray(JDouble))(1)
for i in range(1):
    doubleArray2[i] = JArray(JDouble)(2)
realMatrixImpl2 = RealMatrixImpl(doubleArray1)
doubleArray3 = realMatrix0.operate(doubleArray1)
result = oracle_operate(realMatrixImpl2, doubleArray1)
__record_result__('test3237', 'PASSING', result)

# Test 5873
# --- translated method: test5873 ---
doubleArray0 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray0[i] = JArray(JDouble)(5)
doubleArray1 = JArray(JDouble)(7)
doubleArray1[1] = 0.0
doubleArray1[3] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0, True)
doubleArray2 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray2[i] = JArray(JDouble)(8)
doubleArray2[0] = doubleArray1
doubleArray2[1] = doubleArray1
doubleArray2[2] = doubleArray1
doubleArray2[3] = doubleArray1
doubleArray2[4] = doubleArray1
doubleArray2[5] = doubleArray1
doubleArray2[6] = doubleArray1
realMatrixImpl2 = RealMatrixImpl(doubleArray2)
boolean0 = realMatrixImpl0.isSquare()
realMatrixImpl3 = RealMatrixImpl(doubleArray2)
result = oracle_operate(realMatrixImpl3, doubleArray1)
__record_result__('test5873', 'PASSING', result)

# Test 1784
# --- translated method: test1784 ---
doubleArray0 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray0[i] = JArray(JDouble)(5)
doubleArray1 = JArray(JDouble)(7)
doubleArray1[2] = 0.0
doubleArray1[3] = 0.3654170068914022
doubleArray1[4] = (-3036.449688)
doubleArray1[5] = 78.3
doubleArray1[6] = 0.0
doubleArray0[0] = doubleArray1
doubleArray0[1] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
boolean0 = realMatrixImpl0.isSquare()
result = oracle_operate(realMatrixImpl0, doubleArray1)
__record_result__('test1784', 'PASSING', result)

# Test 296
# --- translated method: test296 ---
doubleArray0 = JArray(JArray(JDouble))(2)
for i in range(2):
    doubleArray0[i] = JArray(JDouble)(5)
doubleArray1 = JArray(JDouble)(7)
doubleArray1[1] = 0.0
doubleArray1[2] = 0.0
doubleArray1[3] = 1.0
doubleArray1[4] = (-3036.449688)
doubleArray1[5] = 78.33831911127
doubleArray1[6] = 0.0
doubleArray0[0] = doubleArray1
doubleArray0[1] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray2 = realMatrixImpl0.operate(doubleArray1)
boolean0 = realMatrixImpl0.isSquare()
result = oracle_operate(realMatrixImpl0, doubleArray2)
__record_result__('test296', 'PASSING', result)

# Test 5998
# --- translated method: test5998 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray1 = JArray(JArray(JDouble))(7)
for i in range(7):
    doubleArray1[i] = JArray(JDouble)(3)
doubleArray1[0] = doubleArray0
doubleArray2 = JArray(JDouble)(7)
doubleArray2[0] = (-1.0)
doubleArray2[1] = 0.0
doubleArray2[2] = 2114.213242431186
doubleArray2[5] = 7011.727335028
doubleArray2[6] = 187.0787171
doubleArray1[1] = doubleArray2
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl0.transpose()
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray3 = realMatrixImpl0.preMultiply(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test5998', 'PASSING', result)

# Test 3799
# --- translated method: test3799 ---
doubleArray0 = JArray(JDouble)(1)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply(1.0E-11)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
result = oracle_operate(realMatrixImpl0, doubleArray0)
__record_result__('test3799', 'PASSING', result)
