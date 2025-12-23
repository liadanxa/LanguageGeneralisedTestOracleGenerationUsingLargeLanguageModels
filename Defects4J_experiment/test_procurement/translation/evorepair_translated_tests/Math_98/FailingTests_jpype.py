# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_98\FailingTests.java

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
from org.jfree.data.time import Day
from org.jfree.data.time import FixedMillisecond
from org.jfree.data.time import Hour
from org.jfree.data.time import Millisecond
from org.jfree.data.time import Minute
from org.jfree.data.time import Month
from org.jfree.data.time import Second
from org.jfree.data.time import SerialDate
from org.jfree.data.time import SimpleTimePeriod
from org.jfree.data.time import SpreadsheetDate
from org.jfree.data.time import TimeSeries
from org.jfree.data.time import TimeSeriesDataItem
from org.jfree.data.time import Week
from org.jfree.data.time import Year
from org.jfree.data.xy import CategoryTableXYDataset
from org.jfree.data.xy import DefaultTableXYDataset
from org.jfree.data.xy import DefaultXYDataset
from org.jfree.data.xy import OHLCDataItem
from org.jfree.data.xy import XYDataItem
from org.jfree.data.xy import XYDatasetTableModel
from org.jfree.data.xy import XYSeries
from org.junit import After
from org.junit import Before
from org.junit import Test
from org.junit.runner import RunWith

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

# Test 26286
# --- translated method: test26286 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))[5]
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
realMatrix0 = realMatrixImpl0.scalarAdd(5532.415139874)
doubleArray1[0] = 5532.415139874
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrix0.operate(doubleArray1)

# Test 931
# --- translated method: test931 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))[5]
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 54
# --- translated method: test54 ---
int0 = 588
realMatrixImpl0 = RealMatrixImpl(588, 588)
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(588)
doubleArray0[1] = JDouble(588)
doubleArray0[2] = JDouble(588)
doubleArray0[3] = (-2113.8783128014416)
double0 = (-1278.7804345412742)
doubleArray0[4] = (-1278.7804345412742)
doubleArray0[5] = JDouble(588)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6118
# --- translated method: test6118 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 22308
# --- translated method: test22308 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 22233
# --- translated method: test22233 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
doubleArray2[3] = JDouble(0)
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((9), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 22101
# --- translated method: test22101 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
intArray0 = JArrayJObject((5), JClass("JInt"))
intArray0[0] = 1406
intArray0[1] = 4
intArray0[2] = 5
intArray0[3] = (-896)
intArray0[4] = (-4326)
realMatrixImpl1.permutation = intArray0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 22020
# --- translated method: test22020 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 0.0
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 22011
# --- translated method: test22011 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[3] = (-316.2138687538371)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21949
# --- translated method: test21949 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21878
# --- translated method: test21878 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.0)
doubleArray0[0] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21718
# --- translated method: test21718 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
doubleArray2[0] = (-2001.0231177319572)
doubleArray2[1] = (-5407.441208523695)
doubleArray2[2] = (-316.2138687538371)
realMatrixImpl0.data = doubleArray1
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21710
# --- translated method: test21710 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
doubleArray2[3] = JDouble(0)
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((9), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21473
# --- translated method: test21473 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[6] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21391
# --- translated method: test21391 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.023117732)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21384
# --- translated method: test21384 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.023117732)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21365
# --- translated method: test21365 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-1737.0)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[6] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
boolean0 = realMatrixImpl0.isSingular()
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21298
# --- translated method: test21298 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-1737.0)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21165
# --- translated method: test21165 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
doubleArray1[6] = doubleArray0
doubleArray1[8] = doubleArray0
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 21094
# --- translated method: test21094 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
doubleArray2[3] = JDouble(0)
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((9), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 20687
# --- translated method: test20687 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 20558
# --- translated method: test20558 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[6] = (-1737.0)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 20206
# --- translated method: test20206 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.023117732)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
doubleArray2[3] = JDouble(23)
intArray0[1] = 23
intArray0[2] = 23
intArray0[3] = 23
intArray0[4] = 23
intArray0[5] = 23
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 19829
# --- translated method: test19829 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.0)
doubleArray0[3] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 19808
# --- translated method: test19808 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 19733
# --- translated method: test19733 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-1737.0)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 19714
# --- translated method: test19714 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.023117732)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 19568
# --- translated method: test19568 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[8] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 19397
# --- translated method: test19397 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 19080
# --- translated method: test19080 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 19045
# --- translated method: test19045 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 17915
# --- translated method: test17915 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16445
# --- translated method: test16445 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 15722
# --- translated method: test15722 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
doubleArray3 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray3[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 31330
# --- translated method: test31330 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-5407.441208523695)
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl1.operate(doubleArray1)

# Test 36532
# --- translated method: test36532 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-5407.441208523695)
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 35722
# --- translated method: test35722 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-5407.441208523695)
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 37083
# --- translated method: test37083 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-5407.441208523695)
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarAdd((-5407.441208523695))
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 38964
# --- translated method: test38964 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarAdd((-5407.441208523695))
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 37244
# --- translated method: test37244 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[1] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 41957
# --- translated method: test41957 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-5407.441208523695)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 1663
# --- translated method: test1663 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[5]
doubleArray2 = JArrayJObject((11), JClass("JDouble"))
doubleArray2[0] = (-2001.0231177319572)
doubleArray1[0] = doubleArray2
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
doubleArray3 = realMatrixImpl0.operate(doubleArray2)
realMatrixImpl1 = RealMatrixImpl(1, 1)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl1.operate(doubleArray2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 864
# --- translated method: test864 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))[5]
doubleArray1 = JArrayJObject((9), JClass("JDouble"))
doubleArray1[0] = 1.0
doubleArray1[1] = 0.0
doubleArray1[2] = (-1.0)
doubleArray1[3] = 0.0
doubleArray1[4] = 0.0
doubleArray2 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 80
# --- translated method: test80 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
double0 = (-1385.8084)
doubleArray0[2] = (-1385.8084)
doubleArray0[3] = 61.074314
double1 = (-5407.441208523695)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = 1.0
doubleArray0[6] = (-2038.79)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
int0 = 0
realMatrix0 = realMatrixImpl0.getRowMatrix(0)
realMatrix1 = realMatrixImpl0.multiply(realMatrix0)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 56
# --- translated method: test56 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = (-1.0)
doubleArray0[1] = (-2720.38185)
doubleArray0[2] = (-3633.10689769)
doubleArray0[3] = 0.0
doubleArray0[4] = 0.0
doubleArray0[5] = 1.0E-11
doubleArray0[6] = (-469.842)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
realMatrixImpl0.operate(doubleArray0)

# Test 16742
# --- translated method: test16742 ---
realMatrixImpl0 = RealMatrixImpl(27, 2)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = JDouble(27)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16674
# --- translated method: test16674 ---
realMatrixImpl0 = RealMatrixImpl(5, 5)
realMatrix0 = realMatrixImpl0.copy()
realMatrix1 = realMatrixImpl0.copy()
double0 = realMatrix1.getDeterminant()
realMatrix2 = realMatrix0.copy()
realMatrixImpl1 = RealMatrixImpl(32, 4)
realMatrix3 = realMatrix0.copy()
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = JDouble(5)
doubleArray0[1] = JDouble(4)
doubleArray0[2] = 1166.9992
doubleArray0[3] = JDouble(32)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl1.operate(doubleArray0)

# Test 16643
# --- translated method: test16643 ---
realMatrixImpl0 = RealMatrixImpl(5, 5)
realMatrix0 = realMatrixImpl0.copy()
realMatrix1 = realMatrixImpl0.copy()
realMatrix2 = realMatrix0.copy()
realMatrixImpl1 = RealMatrixImpl(32, 4)
realMatrix3 = realMatrix0.copy()
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = JDouble(5)
doubleArray0[1] = JDouble(4)
doubleArray0[2] = 1166.9992
doubleArray0[3] = JDouble(32)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl1.operate(doubleArray0)

# Test 16640
# --- translated method: test16640 ---
realMatrixImpl0 = RealMatrixImpl(27, 2)
string0 = realMatrixImpl0.toString()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16628
# --- translated method: test16628 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((16), JClass("JDouble"))[5]
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16492
# --- translated method: test16492 ---
realMatrixImpl0 = RealMatrixImpl(50, 2)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16425
# --- translated method: test16425 ---
realMatrixImpl0 = RealMatrixImpl(27, 2)
realMatrix0 = realMatrixImpl0.transpose()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16176
# --- translated method: test16176 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(1754, 1754)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl1.copy()
doubleArray1 = realMatrix0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrix0.operate(doubleArray1)

# Test 16145
# --- translated method: test16145 ---
realMatrixImpl0 = RealMatrixImpl(77, 2)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = JDouble(77)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16033
# --- translated method: test16033 ---
realMatrixImpl0 = RealMatrixImpl(27, 2)
doubleArray0 = JArrayJObject((3), JClass("JDouble"))[4]
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = JDouble(2)
doubleArray1[1] = 3251.0375
doubleArray1[2] = JDouble(27)
doubleArray1[3] = 1.0E-11
doubleArray1[4] = 1577.8064301
doubleArray0[0] = doubleArray1
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
doubleArray2[0] = 1577.8064301
doubleArray2[1] = 1577.8064301
doubleArray2[2] = 3251.0375
doubleArray2[3] = 1577.8064301
doubleArray2[4] = JDouble(2)
doubleArray2[5] = 1577.8064301
doubleArray2[6] = 3251.0375
doubleArray0[1] = doubleArray2
doubleArray3 = JArrayJObject((7), JClass("JDouble"))
doubleArray3[0] = JDouble(2)
doubleArray3[1] = 1.0E-11
doubleArray3[2] = 1577.8064301
doubleArray3[3] = JDouble(2)
doubleArray3[4] = 1.0E-11
doubleArray3[5] = 1577.8064301
doubleArray3[6] = 1.0E-11
doubleArray0[2] = doubleArray3
realMatrixImpl0.lu = doubleArray0
doubleArray4 = JArrayJObject((2), JClass("JDouble"))
doubleArray4[0] = JDouble(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray4)

# Test 7578
# --- translated method: test7578 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(1742, 1742)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl1.copy()
doubleArray1 = realMatrix0.preMultiply(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrix0.operate(doubleArray1)

# Test 8815
# --- translated method: test8815 ---
realMatrixImpl0 = RealMatrixImpl(32, 2)
realMatrix0 = realMatrixImpl0.copy()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrix0.operate(doubleArray0)

# Test 14686
# --- translated method: test14686 ---
realMatrixImpl0 = RealMatrixImpl(27, 2)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16638
# --- translated method: test16638 ---
realMatrixImpl0 = RealMatrixImpl(8, 2)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16506
# --- translated method: test16506 ---
realMatrixImpl0 = RealMatrixImpl(35, 2)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 16664
# --- translated method: test16664 ---
realMatrixImpl0 = RealMatrixImpl(23, 2)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 15507
# --- translated method: test15507 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray1 = JArrayJObject((3), JClass("JDouble"))[5]
doubleArray1[1] = doubleArray1[0]
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
realMatrix0 = realMatrixImpl0.copy()
realMatrixImpl1 = RealMatrixImpl(doubleArray1[1])
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
doubleArray2[0] = 0.0
doubleArray2[1] = 0.0
doubleArray3 = realMatrixImpl0.operate(doubleArray1[1])
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl1.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 16544
# --- translated method: test16544 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))[8]
doubleArray1 = JArrayJObject((9), JClass("JDouble"))
doubleArray1[0] = JDouble(50)
doubleArray1[1] = JDouble(50)
doubleArray1[2] = JDouble(2)
doubleArray1[3] = JDouble(2)
doubleArray1[4] = JDouble(50)
doubleArray1[5] = JDouble(50)
doubleArray1[6] = JDouble(2)
doubleArray1[7] = (-213.02941963533456)
doubleArray1[8] = JDouble(50)
doubleArray0[0] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0, False)
doubleArray2 = realMatrixImpl0.operate(doubleArray1)
realMatrix0 = realMatrixImpl0.scalarMultiply(1.0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0, True)
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
realMatrix1 = realMatrixImpl2.copy()
realMatrix2 = realMatrixImpl0.getColumnMatrix(2)
realMatrix3 = realMatrixImpl0.copy()
realMatrixImpl3 = RealMatrixImpl(50, 1158)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl3.operate(doubleArray2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 8747
# --- translated method: test8747 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[5]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
doubleArray2 = JArrayJObject((8), JClass("JDouble"))
doubleArray2[0] = 0.0
doubleArray2[1] = 1.0
doubleArray2[2] = 0.0
doubleArray3 = JArrayJObject((2), JClass("JDouble"))
doubleArray3[0] = 0.0
doubleArray3[1] = 0.0
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray3)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4625
# --- translated method: test4625 ---
int0 = 32
int1 = 2
realMatrixImpl0 = RealMatrixImpl(32, 2)
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = JDouble(32)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3993
# --- translated method: test3993 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 2948
# --- translated method: test2948 ---
int0 = 32
int1 = 2
realMatrixImpl0 = RealMatrixImpl(32, 2)
realMatrix0 = realMatrixImpl0.copy()
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = JDouble(32)
doubleArray0[1] = JDouble(2)
realMatrix1 = realMatrixImpl0.copy()
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2319
# --- translated method: test2319 ---
int0 = 32
realMatrixImpl0 = RealMatrixImpl(32, 32)
realMatrix0 = realMatrixImpl0.copy()
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrix0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1643
# --- translated method: test1643 ---
int0 = 32
int1 = 1
realMatrixImpl0 = RealMatrixImpl(32, 1)
realMatrix0 = realMatrixImpl0.copy()
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = JDouble(32)
doubleArray0[1] = JDouble(1)
doubleArray0[2] = JDouble(1)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrix0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 613
# --- translated method: test613 ---
realMatrixImpl0 = RealMatrixImpl(1, 1)
doubleArray0 = realMatrixImpl0.getData()
boolean0 = realMatrixImpl0.isSingular()
doubleArray1 = JArrayJObject((9), JClass("JDouble"))
doubleArray1[0] = JDouble(1)
doubleArray1[1] = JDouble(1)
doubleArray1[2] = 1017.6563681948242
doubleArray1[3] = 1779.7359
doubleArray1[4] = 1017.6563681948242
doubleArray1[5] = JDouble(1)
doubleArray1[6] = JDouble(1)
doubleArray1[7] = JDouble(1)
doubleArray1[8] = JDouble(1)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 10665
# --- translated method: test10665 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(1742, 1742)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 103135
# --- translated method: test103135 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))[2]
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0[0])

# Test 92042
# --- translated method: test92042 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))[1]
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0[1])

# Test 3379
# --- translated method: test3379 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.operate_original(doubleArray0)
realMatrixImpl1 = RealMatrixImpl()
realMatrix0 = realMatrixImpl0.copy()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
realMatrixImpl1.operate(doubleArray0)

# Test 873
# --- translated method: test873 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 2818.0526705783
doubleArray0[1] = 261.8501
doubleArray0[2] = 520.216878
doubleArray0[3] = 0.0
doubleArray0[4] = 0.0
doubleArray0[5] = 0.0
doubleArray0[6] = 1.0E-11
doubleArray1 = JArrayJObject((9), JClass("JDouble"))[0]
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
realMatrixImpl0.operate(doubleArray0)

# Test 61
# --- translated method: test61 ---
realMatrixImpl0 = RealMatrixImpl(1822, 1822)
doubleArray0 = JArrayJObject((4), JClass("JDouble"))[3]
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = JDouble(1822)
doubleArray1[1] = JDouble(1822)
doubleArray1[2] = JDouble(1822)
doubleArray1[3] = 0.0
doubleArray0[0] = doubleArray1
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
doubleArray2[0] = 20.6391566807
doubleArray2[1] = JDouble(1822)
doubleArray2[2] = JDouble(1822)
doubleArray2[3] = 0.0
doubleArray2[4] = JDouble(1822)
doubleArray2[5] = (-1.0)
doubleArray2[6] = 0.0
doubleArray0[1] = doubleArray2
doubleArray3 = JArrayJObject((5), JClass("JDouble"))
doubleArray3[0] = 1832.6705622
doubleArray3[1] = 20.6391566807
doubleArray3[2] = JDouble(1822)
doubleArray3[3] = (-1.0)
doubleArray3[4] = 0.0
doubleArray0[2] = doubleArray3
doubleArray4 = JArrayJObject((5), JClass("JDouble"))
doubleArray4[0] = 0.0
doubleArray4[1] = 0.0
doubleArray4[2] = 1832.6705622
doubleArray4[3] = 1832.6705622
doubleArray4[4] = JDouble(1822)
doubleArray0[3] = doubleArray4
realMatrixImpl0.lu = doubleArray0
doubleArray5 = JArrayJObject((2), JClass("JDouble"))
doubleArray5[0] = JDouble(1822)
doubleArray5[1] = JDouble(1822)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray5)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3_dup1 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 119030
# --- translated method: test119030 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
doubleArray1[0] = 1.0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 119015
# --- translated method: test119015 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))[6]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray2 = JArrayJObject((1), JClass("JDouble"))
doubleArray2[0] = Double.NaN
doubleArray1[2] = doubleArray2
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
realMatrixImpl2 = realMatrixImpl0.subtract(realMatrixImpl1)
int0 = realMatrixImpl2.hashCode()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 118961
# --- translated method: test118961 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 1637
# --- translated method: test1637 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray1 = JArrayJObject((3), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 738
# --- translated method: test738 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 1.0
doubleArray0[2] = 175.260835
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3_dup2 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 119156
# --- translated method: test119156 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))[2]
realMatrixImpl0 = RealMatrixImpl(doubleArray0[0])
realMatrix0 = realMatrixImpl0.scalarMultiply((-4.9E-324))
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 1581
# --- translated method: test1581 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((7), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
realMatrixImpl0.data = doubleArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 23
# --- translated method: test23 ---
int0 = 1089
realMatrixImpl0 = RealMatrixImpl(1089, 1089)
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = JDouble(1089)
doubleArray0[1] = JDouble(1089)
doubleArray0[2] = JDouble(1089)
doubleArray0[3] = JDouble(1089)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3_dup3 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 120164
# --- translated method: test120164 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray1 = JArrayJObject((2), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 3
# --- translated method: test3_dup4 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 126902
# --- translated method: test126902 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray1)

# Test 880
# --- translated method: test880 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
realMatrixImpl0.data = doubleArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 3
# --- translated method: test3_dup5 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 116505
# --- translated method: test116505 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray1 = JArrayJObject((2), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
realMatrixImpl2 = realMatrixImpl0.add(realMatrixImpl1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 5
# --- translated method: test5 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = (-1250.647613)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[4]
double0 = realMatrixImpl0.getTrace()
realMatrixImpl1 = RealMatrixImpl(7, 7)
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl1.operate(doubleArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3_dup6 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)

# Test 117942
# --- translated method: test117942 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate_original(doubleArray0)
doubleArray3 = JArrayJObject((0), JClass("JDouble"))
# Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# vector has wrong length
realMatrixImpl0.operate(doubleArray3)
} catch(Throwable t) {
verifyOracleException(t)

# Test 98037
# --- translated method: test98037 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))[3]
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0[1])

# Test 113225
# --- translated method: test113225 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))[6]
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0[1])

# Test 3
# --- translated method: test3_dup7 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
realMatrixImpl0.operate(doubleArray0)
