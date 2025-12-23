# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_49\FailingTests.java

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
from java.util import Iterator
from java.util import LinkedList
from java.util import List
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from org.apache.commons.math.analysis import UnivariateRealFunction
from org.apache.commons.math.analysis.function import Abs
from org.apache.commons.math.analysis.function import Acos
from org.apache.commons.math.analysis.function import Acosh
from org.apache.commons.math.analysis.function import Asinh
from org.apache.commons.math.analysis.function import Atanh
from org.apache.commons.math.analysis.function import Cosh
from org.apache.commons.math.analysis.function import Exp
from org.apache.commons.math.analysis.function import Floor
from org.apache.commons.math.analysis.function import Gaussian
from org.apache.commons.math.analysis.function import HarmonicOscillator
from org.apache.commons.math.analysis.function import Inverse
from org.apache.commons.math.analysis.function import Log
from org.apache.commons.math.analysis.function import Log1p
from org.apache.commons.math.analysis.function import Logistic
from org.apache.commons.math.analysis.function import Logit
from org.apache.commons.math.analysis.function import Power
from org.apache.commons.math.analysis.function import Rint
from org.apache.commons.math.analysis.function import Sigmoid
from org.apache.commons.math.analysis.function import Sinc
from org.apache.commons.math.analysis.function import Sqrt
from org.apache.commons.math.analysis.function import Tanh
from org.apache.commons.math.analysis.function import Ulp
from org.apache.commons.math.linear import ArrayRealVector
from org.apache.commons.math.linear import OpenMapRealMatrix
from org.apache.commons.math.linear import OpenMapRealVector
from org.apache.commons.math.linear import RealMatrix
from org.apache.commons.math.linear import RealVector
from org.apache.commons.math.util import OpenIntToDoubleHashMap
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

# Test 10608
# --- translated method: test10608 ---
openMapRealVector0 = OpenMapRealVector(2442)
openMapRealVector0.set((-2768.05))
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
int0 = (-1625)
openMapRealVector2 = OpenMapRealVector((-1625))
int1 = openMapRealVector2.getDimension()
openMapRealVector3 = OpenMapRealVector(openMapRealVector0, (-1625))
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 817 != 2,442
openMapRealVector3.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 10314
# --- translated method: test10314 ---
openMapRealVector0 = OpenMapRealVector(2442)
openMapRealVector0.set((-2768.05))
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.getDimension()
openMapRealVector2 = OpenMapRealVector(openMapRealVector0, (-133))
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 2,309 != 2,442
openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 10301
# --- translated method: test10301 ---
int0 = 2442
openMapRealVector0 = OpenMapRealVector(2442)
double0 = (-2768.05)
openMapRealVector0.set((-2768.05))
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
int1 = openMapRealVector0.getDimension()
int2 = (-133)
openMapRealVector2 = OpenMapRealVector(openMapRealVector0, (-133))
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 2,309 != 2,442
openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3321
# --- translated method: test3321 ---
openMapRealVector0 = OpenMapRealVector(2433)
openMapRealVector0.set((-2768.05))
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = OpenMapRealVector()
arrayRealVector1 = ArrayRealVector(openMapRealVector1)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 0 != 2,433
openMapRealVector2.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3103
# --- translated method: test3103 ---
int0 = 2442
openMapRealVector0 = OpenMapRealVector(2442)
double0 = (-2768.05)
openMapRealVector0.set((-2768.05))
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
int1 = openMapRealVector0.getDimension()
openMapRealVector2 = OpenMapRealVector(openMapRealVector0, (-133))
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 2,309 != 2,442
openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9133
# --- translated method: test9133 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[1] = 0.036
doubleArray0[2] = (-1428.54)
doubleArray0[3] = (-1.0)
doubleArray1 = JArray(JClass("java.lang.Double"))(3)
doubleArray1[0] = JObject(0.036, JClass("java.lang.Double"))
doubleArray1[1] = JObject((-1428.54), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-1428.54), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1, (-1.0))
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
boolean0 = openMapRealVector0.isDefaultValue(1.0E-12)
openMapRealVector1 = OpenMapRealVector(doubleArray1, 0.036)
int0 = openMapRealVector0.getDimension()
openMapRealVector2 = OpenMapRealVector(doubleArray1)
openMapRealVector3 = OpenMapRealVector(openMapRealVector2, 3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12344
# --- translated method: test12344 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[1] = 0.036
doubleArray0[2] = (-1428.54)
doubleArray0[3] = 0.036
doubleArray1 = JArray(JClass("java.lang.Double"))(3)
doubleArray1[0] = JObject(0.036, JClass("java.lang.Double"))
doubleArray1[1] = JObject((-1428.54), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-1428.54), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1, 0.036)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
boolean0 = openMapRealVector0.isDefaultValue(1.0E-12)
openMapRealVector1 = OpenMapRealVector(doubleArray1, 0.036)
int0 = openMapRealVector0.getDimension()
openMapRealVector2 = OpenMapRealVector(doubleArray1)
openMapRealVector3 = OpenMapRealVector(openMapRealVector2, 3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8423
# --- translated method: test8423 ---
openMapRealVector0 = OpenMapRealVector(2433)
openMapRealVector0.set((-2768.05))
arrayRealVector0 = ArrayRealVector(2433)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12995
# --- translated method: test12995 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[1] = 0.036
doubleArray0[2] = (-1428.54)
doubleArray0[3] = 0.036
doubleArray1 = JArray(JClass("java.lang.Double"))(3)
doubleArray1[0] = JObject(0.036, JClass("java.lang.Double"))
doubleArray1[1] = JObject((-1428.54), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-1428.54), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1, 0.036)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
boolean0 = openMapRealVector0.isDefaultValue(1.0E-12)
openMapRealVector1 = OpenMapRealVector(doubleArray1, 0.036)
openMapRealVector2 = OpenMapRealVector(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2399
# --- translated method: test2399 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = (-1878.989013616)
doubleArray0[1] = 0.036
doubleArray0[2] = (-1428.53599003)
doubleArray0[3] = (-1.0)
doubleArray0[4] = 292.8674978026
doubleArray0[5] = 428.491955737
doubleArray0[6] = (-1146.0)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 428.491955737)
asinh0 = Asinh()
realVector0 = openMapRealVector0.map(asinh0)
openMapRealVector0.setEntry(1, 670.982485936)
int0 = openMapRealVector0.getMinIndex()
arrayRealVector0 = ArrayRealVector(1, 0.036)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector0.ebeMultiply(realVector0)

# Test 1626
# --- translated method: test1626 ---
openMapRealVector0 = OpenMapRealVector(2442)
openMapRealVector0.set((-2768.05))
openMapRealVector1 = OpenMapRealVector(openMapRealVector0, 2442)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 4,884 != 2,442
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 7763
# --- translated method: test7763 ---
openMapRealVector0 = OpenMapRealVector(900)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(900)
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
doubleArray0[1] = (-1.0)
doubleArray0[2] = 1.0E-12
doubleArray0[3] = JDouble(900)
openMapRealVector2 = OpenMapRealVector(doubleArray0)
realVector0 = openMapRealVector2.mapSubtract(900.0)
openMapRealVector3 = OpenMapRealVector(85, 900)
openMapRealVector4 = openMapRealVector3.mapAdd((-159.1))
openMapRealVector5 = OpenMapRealVector(openMapRealVector0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 85 != 7
openMapRealVector4.ebeMultiply(realVector0)

# Test 8607
# --- translated method: test8607 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
double0 = Double(0)
doubleArray0[0] = double0
double1 = Double(JDouble(doubleArray0[0]))
doubleArray0[1] = double1
double2 = Double(JDouble(doubleArray0[0]))
doubleArray0[2] = double2
double3 = Double(JDouble(doubleArray0[1]))
doubleArray0[3] = double3
double4 = Double(1.0)
doubleArray0[4] = double4
double5 = Double(1.0)
doubleArray0[5] = double5
double6 = Double(JDouble(doubleArray0[5]))
doubleArray0[6] = double6
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAdd(0)
openMapRealVector2 = openMapRealVector0.mapAddToSelf(JDouble(doubleArray0[0]))
iterator0 = openMapRealVector0.sparseIterator()
realVector0 = openMapRealVector1.add(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
doubleArray1[0] = JDouble(doubleArray0[5])
openMapRealVector3 = openMapRealVector2.append(doubleArray1)
openMapRealVector4 = openMapRealVector1.append(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5.set(JDouble(doubleArray0[4]))
double7 = openMapRealVector2.getNorm()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector5.ebeMultiply(realVector0)

# Test 8517
# --- translated method: test8517 ---
openMapRealVector0 = OpenMapRealVector(124)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract((-1420.3111)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
ulp0 = Ulp()
double0 = ulp0.value(2728.0)
doubleArray0 = openMapRealVector1.toArray()
openMapRealVector2 = JObject(openMapRealVector1.map(ulp0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector0.set((-0.25220642884976113))
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector3.cosine(doubleArray0)
double2 = ulp0.value(4.547473508864641E-13)
boolean0 = openMapRealVector0.isDefaultValue(847.8273)
openMapRealVector4 = openMapRealVector0.ebeDivide(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8630
# --- translated method: test8630 ---
openMapRealVector0 = OpenMapRealVector(144)
openMapRealVector1 = OpenMapRealVector(144, 144)
realVector0 = openMapRealVector0.mapMultiply(144)
double0 = realVector0.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.ebeMultiply(realVector0)
openMapRealVector3 = openMapRealVector1.ebeMultiply_original(openMapRealVector0)
openMapRealVector4 = openMapRealVector3.mapAdd(1.0E-12)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector4.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8763
# --- translated method: test8763 ---
openMapRealVector0 = OpenMapRealVector(127)
openMapRealVector1 = openMapRealVector0.mapAdd(127)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1768
# --- translated method: test1768 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(6)
double0 = Double(1766.354374721)
doubleArray0[0] = double0
double1 = Double(JDouble(doubleArray0[0]))
doubleArray0[1] = double1
double2 = Double(1.0E-12)
doubleArray0[2] = double2
double3 = Double(0.0)
doubleArray0[3] = double3
double4 = Double(JDouble(doubleArray0[1]))
doubleArray0[4] = double4
double5 = Double(1.0E-12)
doubleArray0[5] = double5
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 66
# --- translated method: test66 ---
openMapRealVector0 = OpenMapRealVector(0, 1698)
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = JDouble(0)
doubleArray0[1] = JDouble(1698)
doubleArray0[2] = JDouble(0)
doubleArray0[3] = 1.0E-12
doubleArray0[4] = JDouble(0)
doubleArray0[5] = (-108.5425251934706)
doubleArray0[6] = JDouble(0)
openMapRealVector1 = OpenMapRealVector(doubleArray0, (-1051.61))
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 0 != 7
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9942
# --- translated method: test9942 ---
openMapRealVector0 = OpenMapRealVector(129, 129, 129)
openMapRealVector1 = openMapRealVector0.mapAdd(129)
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
openMapRealVector2 = openMapRealVector1.append((-1549.1285786))
doubleArray0[0] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector3 = OpenMapRealVector(doubleArray0, JDouble(doubleArray0[0]))
boolean0 = openMapRealVector0.equals(openMapRealVector3)
openMapRealVector4 = openMapRealVector1.subtract(openMapRealVector0)
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector4.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9631
# --- translated method: test9631 ---
openMapRealVector0 = OpenMapRealVector(129, 129, 129)
openMapRealVector1 = openMapRealVector0.mapAdd(129)
openMapRealVector2 = openMapRealVector1.subtract(openMapRealVector0)
object0 = Object()
openMapRealVector3 = OpenMapRealVector((-562), (-562), 1.0E-12)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9788
# --- translated method: test9788 ---
openMapRealVector0 = OpenMapRealVector(608, 587, 608)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(608)
doubleArray0 = JArrayJObject((18), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
openMapRealVector3 = JObject(openMapRealVector1.mapSubtractToSelf(1.0E-12), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray0[1] = 0.4342944622039795
openMapRealVector4 = OpenMapRealVector(doubleArray0)
openMapRealVector5 = OpenMapRealVector()
openMapRealVector6 = openMapRealVector1.append(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 18 != 608
openMapRealVector4.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 10022
# --- translated method: test10022 ---
openMapRealVector0 = OpenMapRealVector(0)
openMapRealVector1 = openMapRealVector0.append(JDouble(0))
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 1.0E-12
doubleArray0[2] = 1.0E-12
openMapRealVector2 = OpenMapRealVector(doubleArray0)
openMapRealVector3 = OpenMapRealVector()
openMapRealVector4 = openMapRealVector3.append(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector_OpenMapEntry0 = openMapRealVector1.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
openMapRealVector5 = OpenMapRealVector(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9451
# --- translated method: test9451 ---
object0 = Object()
openMapRealVector0 = OpenMapRealVector(608, 2030)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0, 608)
log0 = Log()
double0 = Double(1254.2878026707506)
double1 = Double(0.0)
double2 = openMapRealVector1.getNorm()
double3 = Double(224.9)
double4 = Double(608)
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
doubleArray0[0] = double3
openMapRealVector2 = OpenMapRealVector(doubleArray0)
iterator0 = openMapRealVector0.iterator()
openMapRealVector3 = OpenMapRealVector(openMapRealVector0, 2030)
openMapRealVector4 = openMapRealVector0.mapAdd(0.0)
int0 = openMapRealVector2.hashCode()
arrayRealVector0 = ArrayRealVector(608)
openMapRealVector3.setSubVector(1, JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
arrayRealVector1 = ArrayRealVector()
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 608 != 0
openMapRealVector4.ebeMultiply(JObject(arrayRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8849
# --- translated method: test8849 ---
openMapRealVector0 = OpenMapRealVector(608, 587, 608)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(608)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
openMapRealVector3 = openMapRealVector0.append(doubleArray0)
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 0.647354698002225
openMapRealVector4 = OpenMapRealVector(doubleArray0)
openMapRealVector0.checkVectorDimensions(608)
openMapRealVector5 = OpenMapRealVector()
openMapRealVector6 = openMapRealVector1.append(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = OpenMapRealVector()
arrayRealVector0 = ArrayRealVector(587)
arrayRealVector1 = ArrayRealVector(openMapRealVector7, arrayRealVector0)
openMapRealVector8 = openMapRealVector3.append(JObject(arrayRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector9 = openMapRealVector8.mapAdd(13.07)
openMapRealVector_OpenMapEntry0 = openMapRealVector8.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 608 != 1,197
openMapRealVector0.ebeMultiply(JObject(openMapRealVector9, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8176
# --- translated method: test8176 ---
object0 = Object()
openMapRealVector0 = OpenMapRealVector(608, 2040)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0, 608)
log0 = Log()
double0 = Double(1254.2878026707506)
double1 = Double(0.0)
double2 = openMapRealVector1.getNorm()
double3 = Double(224.9)
double4 = Double(608)
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
doubleArray0[0] = double3
openMapRealVector2 = OpenMapRealVector(doubleArray0)
iterator0 = openMapRealVector0.iterator()
openMapRealVector3 = OpenMapRealVector(openMapRealVector0, 2040)
openMapRealVector4 = openMapRealVector0.mapAdd(0.0)
int0 = openMapRealVector4.hashCode()
arrayRealVector0 = ArrayRealVector(608)
openMapRealVector3.setSubVector(1, JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
int1 = 743
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 608 != 1,216
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 6778
# --- translated method: test6778 ---
openMapRealVector0 = OpenMapRealVector(608, 587, 608)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(608)
doubleArray0 = JArrayJObject((18), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 0.4342944622039795
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = OpenMapRealVector()
openMapRealVector5 = openMapRealVector1.append(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector_OpenMapEntry0 = openMapRealVector5.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
openMapRealVector6 = OpenMapRealVector(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector3.ebeMultiply(JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9914
# --- translated method: test9914 ---
openMapRealVector0 = OpenMapRealVector(594, 594, 594)
openMapRealVector1 = openMapRealVector0.mapAdd(594)
openMapRealVector2 = openMapRealVector1.ebeDivide(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2.unitize()
openMapRealVector3 = openMapRealVector1.subtract(openMapRealVector1)
openMapRealVector4 = OpenMapRealVector(openMapRealVector3, 594)
openMapRealVector5 = OpenMapRealVector(250, 111, 1.0E-12)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9446
# --- translated method: test9446 ---
openMapRealVector0 = OpenMapRealVector(129, 129, 129)
openMapRealVector1 = openMapRealVector0.mapAdd(129)
openMapRealVector2 = openMapRealVector1.subtract(openMapRealVector0)
object0 = Object()
openMapRealVector3 = OpenMapRealVector((-562))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9475
# --- translated method: test9475 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 2300.3059508073
openMapRealVector0 = OpenMapRealVector(doubleArray0)
realVector0 = openMapRealVector0.mapDivideToSelf(2300.3059508073)
openMapRealVector1 = openMapRealVector0.mapAdd((-1.0))
openMapRealVector2 = OpenMapRealVector(551, 1.0E-12)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 2 != 551
openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 4345
# --- translated method: test4345 ---
openMapRealVector0 = OpenMapRealVector(0)
openMapRealVector1 = OpenMapRealVector(61, 61, 0)
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
doubleArray0[1] = JDouble(0)
doubleArray0[2] = 1.0E-12
openMapRealVector2 = openMapRealVector1.append(doubleArray0)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = OpenMapRealVector(openMapRealVector3, 2390)
openMapRealVector5 = OpenMapRealVector(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector3.ebeMultiply(JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))

# Test 116
# --- translated method: test116 ---
openMapRealVector0 = OpenMapRealVector(110, 110)
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
doubleArray0[1] = JDouble(110)
doubleArray0[2] = JDouble(110)
doubleArray0[3] = 1.0E-12
doubleArray0[4] = JDouble(110)
doubleArray0[5] = JDouble(110)
doubleArray0[6] = 0.0
doubleArray0[7] = JDouble(110)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 110 != 8
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 14206
# --- translated method: test14206 ---
openMapRealVector0 = OpenMapRealVector(2)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = JDouble(2)
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
realVector0 = openMapRealVector0.mapMultiplyToSelf(1493.9526720858)
openMapRealVector2 = openMapRealVector0.append(doubleArray0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 4 != 2
openMapRealVector2.ebeMultiply(realVector0)

# Test 14011
# --- translated method: test14011 ---
openMapRealVector0 = OpenMapRealVector(1536, 1536, 235.951406)
arrayRealVector0 = ArrayRealVector(1536, 1536)
openMapRealVector1 = openMapRealVector0.ebeMultiply_original(arrayRealVector0)
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 235.951406
doubleArray0[1] = 1.0E-12
doubleArray1 = JArray(JClass("java.lang.Double"))(5)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[2] = JObject(235.951406, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
double0 = Double.valueOf((-0.09782841377787577))
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13165
# --- translated method: test13165 ---
openMapRealVector0 = OpenMapRealVector(1536, 1536, 235.951406)
arrayRealVector0 = ArrayRealVector(1536)
openMapRealVector1 = openMapRealVector0.ebeMultiply_original(arrayRealVector0)
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 235.951406
doubleArray0[1] = 1.0E-12
doubleArray1 = JArray(JClass("java.lang.Double"))(5)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[2] = JObject(235.951406, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
double0 = Double.valueOf((-0.09782841377787577))
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13891
# --- translated method: test13891 ---
openMapRealVector0 = OpenMapRealVector(36, 36)
arrayRealVector0 = ArrayRealVector(197)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
realVector0 = openMapRealVector1.mapMultiplyToSelf(1.0E-12)
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
openMapRealVector2 = openMapRealVector0.append(doubleArray0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 41 != 36
openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13861
# --- translated method: test13861 ---
openMapRealVector0 = OpenMapRealVector(2, 2)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0, 2)
openMapRealVector2 = OpenMapRealVector(1538)
openMapRealVector3 = openMapRealVector0.mapAdd((-3593.9))
openMapRealVector4 = JObject(openMapRealVector1.mapSubtractToSelf((-3593.9)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double0 = openMapRealVector4.getL1Distance(openMapRealVector2)
openMapRealVector5 = OpenMapRealVector(1538)
boolean0 = openMapRealVector4.equals(openMapRealVector5)
double1 = Double(1190.300858225531)
openMapRealVector6 = JObject(openMapRealVector1.add((RealVector) openMapRealVector4), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double2 = openMapRealVector1.getDistance(openMapRealVector5)
openMapRealVector2.setSubVector(0, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = OpenMapRealVector(openMapRealVector0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 2 != 4
openMapRealVector0.ebeMultiply(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13300
# --- translated method: test13300 ---
openMapRealVector0 = OpenMapRealVector(2, 2)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0, 2)
double0 = (-3593.9)
openMapRealVector2 = OpenMapRealVector(1538)
openMapRealVector3 = openMapRealVector0.mapAdd((-3593.9))
openMapRealVector4 = JObject(openMapRealVector1.mapSubtractToSelf((-3593.9)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double1 = openMapRealVector4.getL1Distance(openMapRealVector2)
openMapRealVector5 = OpenMapRealVector(1538)
boolean0 = openMapRealVector4.equals(openMapRealVector5)
double2 = Double(1190.300858225531)
openMapRealVector6 = JObject(openMapRealVector1.add((RealVector) openMapRealVector4), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double3 = openMapRealVector1.getDistance(openMapRealVector5)
openMapRealVector2.setSubVector(0, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = OpenMapRealVector(openMapRealVector0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 2 != 4
openMapRealVector0.ebeMultiply(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12072
# --- translated method: test12072 ---
openMapRealVector0 = OpenMapRealVector(2)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArray(JClass("java.lang.Double"))(8)
doubleArray0[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[3] = JObject(1.0E-12, JClass("java.lang.Double"))
double0 = Double(1087.9011)
doubleArray0[4] = double0
doubleArray0[5] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[6] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[7] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector2 = OpenMapRealVector(doubleArray0)
double1 = Double.valueOf(715.5201)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 11806
# --- translated method: test11806 ---
openMapRealVector0 = OpenMapRealVector(0)
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 3128.6086776240577
doubleArray0[2] = 3128.6086776240577
doubleArray0[3] = 1.0E-12
doubleArray0[6] = 1.0E-12
openMapRealVector1 = OpenMapRealVector(doubleArray0)
arrayRealVector0 = ArrayRealVector(doubleArray0, False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 4360
# --- translated method: test4360 ---
openMapRealVector0 = OpenMapRealVector(2)
openMapRealVector1 = OpenMapRealVector(2, 2)
openMapRealVector2 = OpenMapRealVector(2, 1.0E-12)
doubleArray0 = JArray(JClass("java.lang.Double"))(2)
doubleArray0[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = OpenMapRealVector(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
object0 = Object()
openMapRealVector5 = OpenMapRealVector(25)
boolean0 = openMapRealVector1.equals(openMapRealVector5)
double0 = Double((-732.170373479))
realVector0 = openMapRealVector3.add(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2729
# --- translated method: test2729 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 1.2246467991473532E-16
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(1.2246467991473532E-16, JClass("java.lang.Double"))
double0 = Double(JDouble(doubleArray1[0]))
doubleArray1[1] = double0
doubleArray1[2] = JObject(1.2246467991473532E-16, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.2246467991473532E-16, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1, 428.53299050646893)
openMapRealVector0.set(JDouble(doubleArray1[2]))
boolean0 = openMapRealVector0.isDefaultValue(JDouble(doubleArray1[0]))
openMapRealVector1 = OpenMapRealVector()
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 4 != 0
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1793
# --- translated method: test1793 ---
openMapRealVector0 = OpenMapRealVector(31)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
int0 = openMapRealVector1.hashCode()
int1 = openMapRealVector0.hashCode()
openMapRealVector1.set(1095.0)
double0 = (-3301.947235)
boolean0 = openMapRealVector1.isDefaultValue((-3301.947235))
openMapRealVector2 = OpenMapRealVector()
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 0 != 31
openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 829
# --- translated method: test829 ---
openMapRealVector0 = OpenMapRealVector((-2809))
int0 = openMapRealVector0.hashCode()
int1 = openMapRealVector0.hashCode()
openMapRealVector0.set(1095.0)
boolean0 = openMapRealVector0.isDefaultValue(1.0E-12)
openMapRealVector1 = OpenMapRealVector()
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# -2,809 != 0
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12019
# --- translated method: test12019 ---
openMapRealVector0 = OpenMapRealVector(2)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = JDouble(2)
doubleArray0[1] = JDouble(2)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
arrayRealVector0 = ArrayRealVector()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 14925
# --- translated method: test14925 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 555.1418)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(840.8178)
openMapRealVector2 = openMapRealVector1.copy()
openMapRealVector1.unitize()
openMapRealVector3 = OpenMapRealVector(openMapRealVector0, 47)
openMapRealVector4 = openMapRealVector1.append(openMapRealVector3)
openMapRealVector5 = openMapRealVector1.append(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 14871
# --- translated method: test14871 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = openMapRealVector0.unitVector()
realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext()
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
arrayRealVector4 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector3.outerProduct((RealVector) arrayRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 14439
# --- translated method: test14439 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 5.0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(1002.362970089495)
arrayRealVector0 = JObject(openMapRealVector0.add(doubleArray0), JClass("org.apache.commons.math.linear.ArrayRealVector"))
openMapRealVector0.checkVectorDimensions(openMapRealVector1)
openMapRealVector0.set((-0.010714690733195933))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, openMapRealVector0)
openMapRealVector3 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector0.outerProduct((RealVector) arrayRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector0.append(doubleArray0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 5 != 10
openMapRealVector2.ebeMultiply(JObject(arrayRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13973
# --- translated method: test13973 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 5.0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(1002.362970089495)
arrayRealVector0 = JObject(openMapRealVector0.add(doubleArray0), JClass("org.apache.commons.math.linear.ArrayRealVector"))
openMapRealVector0.checkVectorDimensions(openMapRealVector1)
openMapRealVector0.set((-0.010714690733195933))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector2.subtract(openMapRealVector0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, openMapRealVector0)
openMapRealVector4 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector0.outerProduct((RealVector) arrayRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector5 = openMapRealVector0.append(doubleArray0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 5 != 10
openMapRealVector3.ebeMultiply(JObject(arrayRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12455
# --- translated method: test12455 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = openMapRealVector0.unitVector()
realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext()
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
arrayRealVector4 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector5 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector3.outerProduct((RealVector) arrayRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(arrayRealVector5, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13097
# --- translated method: test13097 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = openMapRealVector0.unitVector()
realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext()
boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext()
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
arrayRealVector4 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector5 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector3.outerProduct((RealVector) arrayRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(arrayRealVector5, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13322
# --- translated method: test13322 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = openMapRealVector0.unitVector()
realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext()
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
arrayRealVector4 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector5 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector3.outerProduct((RealVector) arrayRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 15577
# --- translated method: test15577 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector4 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector3.outerProduct((RealVector) arrayRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 7341
# --- translated method: test7341 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray1 = JArrayJObject((2), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray1, (-1726.35204625))
openMapRealVector1 = openMapRealVector0.mapAdd(1316.0)
realVector0 = openMapRealVector1.add(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector0.getL1Norm()
arrayRealVector0 = ArrayRealVector(doubleArray1, doubleArray0)
doubleArray2 = JArray(JClass("java.lang.Double"))(4)
doubleArray2[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray2[1] = JObject(0.0, JClass("java.lang.Double"))
doubleArray2[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray2[3] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector2 = OpenMapRealVector(doubleArray2, JDouble(doubleArray2[3]))
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.OpenMapSparseIterator()
realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next()
iterator0 = openMapRealVector0.iterator()
int0 = 2145682560
openMapRealVector3 = OpenMapRealVector(openMapRealVector2, 2145682560)
openMapRealVector3.setSubVector(2145682560, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector_OpenMapEntry0 = openMapRealVector0.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
openMapRealVector4 = OpenMapRealVector(openMapRealVector3)
openMapRealVector5 = OpenMapRealVector()
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 4 != 0
openMapRealVector2.ebeMultiply(JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))

# Test 5264
# --- translated method: test5264 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 5.0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(1002.362970089495)
openMapRealVector1.unitize()
openMapRealVector2 = OpenMapRealVector(2147082461, 7.368E300)
openMapRealVector3 = openMapRealVector2.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3635
# --- translated method: test3635 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1517.99218170457)
openMapRealVector1 = openMapRealVector0.mapAdd(0.06666666666666667)
double0 = Double(995.2991592963)
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector0, doubleArray0)
arrayRealVector3 = ArrayRealVector(doubleArray0, arrayRealVector0)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))
doubleArray1[0] = 995.2991592963
doubleArray1[1] = 1.0E-12
arrayRealVector4 = ArrayRealVector(doubleArray1, doubleArray1)
arrayRealVector5 = ArrayRealVector(arrayRealVector4, arrayRealVector0)
arrayRealVector6 = ArrayRealVector(openMapRealVector1, arrayRealVector1)
arrayRealVector7 = ArrayRealVector(arrayRealVector4, arrayRealVector6)
arrayRealVector8 = ArrayRealVector(arrayRealVector4, arrayRealVector7)
arrayRealVector9 = ArrayRealVector(arrayRealVector6, arrayRealVector0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 3 != 0
openMapRealVector1.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 14188
# --- translated method: test14188 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 5.0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(5.0)
openMapRealVector1.unitize()
openMapRealVector2 = openMapRealVector1.append(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 120
# --- translated method: test120 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 1.0
doubleArray0[1] = 92.1
doubleArray0[2] = 0.0
doubleArray0[3] = (-431.33741792956187)
openMapRealVector0 = OpenMapRealVector(doubleArray0, (-431.33741792956187))
realVector0 = openMapRealVector0.mapMultiplyToSelf((-431.33741792956187))
realVector1 = openMapRealVector0.combineToSelf(0.0952233225107193, (-8.0E298), doubleArray0)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 1.0
openMapRealVector1 = openMapRealVector0.ebeMultiply_original(realVector1)
realVector2 = openMapRealVector0.projection(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray1[1] = 0.0
double0 = openMapRealVector1.getNorm()
doubleArray1[2] = 1.0E-12
doubleArray1[3] = (-431.33741792956187)
doubleArray1[4] = 1.0
double1 = openMapRealVector1.getLInfNorm()
doubleArray2 = openMapRealVector1.toArray()
realMatrix0 = openMapRealVector0.outerProduct(doubleArray1)
openMapRealVector2 = openMapRealVector0.subtract(realVector2)
double2 = openMapRealVector0.dotProduct(openMapRealVector2)
realVector3 = openMapRealVector1.projection(realVector0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 4 != 5
openMapRealVector0.ebeMultiply(doubleArray1)

# Test 106
# --- translated method: test106 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = 2155.7301619175
doubleArray0[1] = 413.31634031
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray0[4] = (-2055.0936)
doubleArray0[5] = 1971.619
doubleArray0[6] = 1.0E-9
doubleArray0[7] = 2719.653436
doubleArray0[8] = (-2675.9124)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 0.0)
openMapRealVector1 = OpenMapRealVector(2708, 0, (-1.7168146928204135))
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 9 != 2,708
openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 16243
# --- translated method: test16243 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
double0 = openMapRealVector0.getMaxValue()
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector1.set(1597.9168585648492)
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
openMapRealVector0.setSubVector(0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = OpenMapRealVector(openMapRealVector2)
arrayRealVector0 = ArrayRealVector(doubleArray0)
openMapRealVector4 = openMapRealVector1.append(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
realVector0 = openMapRealVector1.projection(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2.set(441)
double1 = openMapRealVector4.getL1Distance(openMapRealVector1)
openMapRealVector_OpenMapSparseIterator1 = openMapRealVector2.OpenMapSparseIterator()
openMapRealVector5 = openMapRealVector2.copy()
openMapRealVector6 = openMapRealVector3.append(doubleArray0)
openMapRealVector0.set(0.0)
openMapRealVector7 = openMapRealVector1.append(openMapRealVector2)
double2 = Double(551.478371926369)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 12 != 6
openMapRealVector6.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 16372
# --- translated method: test16372 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[0] = (-11.992011487405346)
doubleArray0[2] = (-1543.326)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
realVector0 = openMapRealVector0.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.mapAdd(0.0)
openMapRealVector3 = OpenMapRealVector(realVector0)
openMapRealVector4 = openMapRealVector0.subtract(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector2.append(doubleArray0)
openMapRealVector3.set(1.0E-12)
openMapRealVector6 = OpenMapRealVector((-2366), 2433)
openMapRealVector7 = openMapRealVector4.ebeMultiply(doubleArray0)
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector5.OpenMapSparseIterator()
iterator0 = openMapRealVector4.sparseIterator()
double0 = Double(1.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 18258
# --- translated method: test18258 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
doubleArray1 = JArray(JClass("java.lang.Double"))(7)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
double0 = Double(1597.9168585648492)
doubleArray1[1] = double0
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[4] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[5] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[6] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector1 = OpenMapRealVector(doubleArray1)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(doubleArray1)
boolean0 = openMapRealVector3.isNaN()
realVector0 = openMapRealVector2.add(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray2 = openMapRealVector1.getData()
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector1.OpenMapSparseIterator()
openMapRealVector4 = OpenMapRealVector(doubleArray0)
openMapRealVector4.set((-1505.751))
openMapRealVector5 = OpenMapRealVector(doubleArray2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector5.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 17235
# --- translated method: test17235 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
doubleArray1 = JArray(JClass("java.lang.Double"))(7)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
double0 = Double(1597.9168585648492)
doubleArray1[1] = double0
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[4] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[5] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[6] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector1 = OpenMapRealVector(doubleArray1)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(doubleArray1)
realVector0 = openMapRealVector2.add(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray2 = openMapRealVector1.getData()
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector1.OpenMapSparseIterator()
openMapRealVector4 = OpenMapRealVector(doubleArray0)
openMapRealVector4.set((-1505.751))
openMapRealVector5 = OpenMapRealVector(doubleArray2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector5.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 18041
# --- translated method: test18041 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = 0.0
doubleArray0[1] = 0.0
doubleArray0[2] = (-1543.326)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = JObject(openMapRealVector0.add((RealVector) openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = openMapRealVector0.getData()
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
openMapRealVector2.set(0.0)
openMapRealVector3 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
openMapRealVector3.checkVectorDimensions(openMapRealVector1)
openMapRealVector3.set(3086.652)
openMapRealVector_OpenMapSparseIterator1 = openMapRealVector2.OpenMapSparseIterator()
openMapRealVector5 = openMapRealVector2.mapAddToSelf((-171.979674884499))
openMapRealVector6 = openMapRealVector2.copy()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 17922
# --- translated method: test17922 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[4] = 6.283185307179586
doubleArray0[2] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiplyToSelf(1282.46494323497), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector2.add(openMapRealVector1)
openMapRealVector4 = openMapRealVector0.mapAddToSelf(1282.46494323497)
int0 = openMapRealVector3.getMaxIndex()
openMapRealVector5 = openMapRealVector2.ebeMultiply_original(openMapRealVector2)
openMapRealVector6 = openMapRealVector5.append(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector2.subtract(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector1.set(943.3781825838228)
openMapRealVector8 = openMapRealVector2.subtract(openMapRealVector4)
openMapRealMatrix0 = JObject(openMapRealVector8.outerProduct((RealVector) openMapRealVector4), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector9 = JObject(openMapRealVector2.add((RealVector) openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector10 = openMapRealVector8.append(doubleArray0)
openMapRealVector11 = OpenMapRealVector(1, 1.0E-12)
boolean0 = openMapRealVector0.isNaN()
openMapRealVector12 = OpenMapRealVector(doubleArray0)
openMapRealVector13 = JObject(openMapRealVector2.projection((RealVector) openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector14 = OpenMapRealVector(JObject(openMapRealVector8, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector15 = openMapRealVector14.ebeMultiply(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))

# Test 15670
# --- translated method: test15670 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
double0 = openMapRealVector0.getMaxValue()
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector1.set(1597.9168585648492)
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
openMapRealVector0.setSubVector(0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = OpenMapRealVector(openMapRealVector2)
arrayRealVector0 = ArrayRealVector(doubleArray0)
openMapRealVector4 = openMapRealVector1.append(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
realVector0 = openMapRealVector1.projection(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2.set(441)
double1 = openMapRealVector4.getL1Distance(openMapRealVector1)
openMapRealVector_OpenMapSparseIterator1 = openMapRealVector2.OpenMapSparseIterator()
openMapRealVector5 = openMapRealVector2.copy()
openMapRealVector6 = openMapRealVector3.append(doubleArray0)
openMapRealVector7 = openMapRealVector1.append(openMapRealVector2)
openMapRealVector8 = openMapRealVector2.copy()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 4355
# --- translated method: test4355 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
double0 = Double(0.0)
doubleArray0[0] = double0
double1 = Double(0.08371849358081818)
doubleArray0[1] = double1
double2 = Double(0.08371849358081818)
doubleArray0[2] = double2
double3 = Double((-551.0696815513096))
doubleArray0[3] = double3
double4 = Double(3296.69746)
doubleArray0[4] = double4
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = JDouble(doubleArray0[4])
doubleArray1[1] = 0.08371849358081818
doubleArray1[2] = 3296.69746
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = OpenMapRealVector(doubleArray1)
openMapRealVector3 = openMapRealVector2.append(0.875)
gaussian0 = Gaussian()
realVector0 = openMapRealVector2.mapToSelf(gaussian0)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 5 != 4
openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3694
# --- translated method: test3694 ---
openMapRealVector0 = OpenMapRealVector(38)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract((-3940.34558650609)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1020
# --- translated method: test1020 ---
double0 = Double(576.191372612)
int0 = 22
openMapRealVector0 = OpenMapRealVector(22)
openMapRealVector1 = openMapRealVector0.mapAdd(22)
doubleArray0 = openMapRealVector0.toArray()
double1 = openMapRealVector0.getDistance(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.unitVector()
boolean0 = openMapRealVector2.isDefaultValue(576.191372612)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$6
# map has been modified while iterating
openMapRealVector2.ebeMultiply(doubleArray0)

# Test 8182
# --- translated method: test8182 ---
openMapRealVector0 = OpenMapRealVector(38)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract(1.0E-12), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12514
# --- translated method: test12514 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isInfinite()
openMapRealVector1 = openMapRealVector0.mapAdd(1901.9077742213728)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
atanh0 = Atanh()
realVector0 = openMapRealVector2.map(atanh0)
openMapRealVector1.checkVectorDimensions(62)
double0 = openMapRealVector2.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = openMapRealVector1.mapAdd(1901.9077742213728)
double1 = openMapRealVector3.getLInfNorm()
double2 = openMapRealVector3.getLInfDistance(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12483
# --- translated method: test12483 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
double0 = Double(62)
openMapRealVector1 = openMapRealVector0.mapAdd(1899.3135653851639)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 5060
# --- translated method: test5060 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
openMapRealVector0.setSubVector(0, doubleArray0)
double0 = openMapRealVector0.dotProduct(openMapRealVector0)
openMapRealVector1 = openMapRealVector0.mapAdd(1899.428227707)
openMapRealVector2 = OpenMapRealVector(doubleArray0, 0.15)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8890
# --- translated method: test8890 ---
openMapRealVector0 = OpenMapRealVector()
arrayRealVector0 = ArrayRealVector(932)
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 0 != 932
openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 16026
# --- translated method: test16026 ---
double0 = Double(0.0)
double1 = Double((-566.0))
double2 = Double(1.0E-12)
double3 = Double(1.0E-12)
double4 = Double(551.9581850479)
double5 = Double(1.0E-12)
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
doubleArray0[0] = double5
doubleArray0[1] = double1
double6 = Double(2456.5318)
doubleArray0[2] = double6
doubleArray0[3] = double2
doubleArray0[4] = double4
doubleArray0[5] = double2
double7 = Double.valueOf(2453.9941)
doubleArray0[6] = double7
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(Integer.MAX_VALUE)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double8 = openMapRealVector0.getDistance(openMapRealVector2)
openMapRealVector3 = OpenMapRealVector(openMapRealVector0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 15973
# --- translated method: test15973 ---
double0 = Double(0.0)
double1 = Double((-566.0))
double2 = Double(1.0E-12)
double3 = Double(1.0E-12)
double4 = Double(551.9581850479)
double5 = Double(1.0E-12)
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
doubleArray0[0] = double5
doubleArray0[1] = double1
double6 = Double(2456.5318)
doubleArray0[2] = double6
doubleArray0[3] = double2
doubleArray0[4] = double4
doubleArray0[5] = double2
double7 = Double.valueOf(2453.9941)
doubleArray0[6] = double7
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
int0 = openMapRealVector0.getMaxIndex()
openMapRealVector1.unitize()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 14135
# --- translated method: test14135 ---
double0 = Double(0.0)
double1 = Double((-566.0))
double2 = Double(1.0E-12)
double3 = Double(1.0E-12)
double4 = Double(551.9581850479)
double5 = Double(1.0E-12)
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
doubleArray0[0] = double5
doubleArray0[1] = double1
double6 = Double(2456.5318)
doubleArray0[2] = double6
doubleArray0[3] = double2
doubleArray0[4] = double4
doubleArray0[5] = double2
double7 = Double.valueOf(2453.9941)
doubleArray0[6] = double7
openMapRealVector0 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector0.hashCode()
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector1.subtract(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray1 = JArrayJObject((9), JClass("JDouble"))
doubleArray1[0] = 1.0E-12
doubleArray1[1] = 1.0E-12
doubleArray1[2] = 1.0E-12
doubleArray1[3] = 2456.5318
doubleArray1[4] = 2453.9941
doubleArray1[5] = 551.9581850479
doubleArray1[6] = 1.0E-12
doubleArray1[7] = 1.0E-12
doubleArray1[8] = JDouble(doubleArray0[0])
realMatrix0 = openMapRealVector0.outerProduct(doubleArray1)
double8 = openMapRealVector1.dotProduct(openMapRealVector0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3461
# --- translated method: test3461 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 720.8381054251839
double0 = Double(4907.3273774027)
double1 = Double(720.8381054251839)
double2 = Double(600.0)
double3 = Double(720.8381054251839)
double4 = Double(600.0)
doubleArray1 = JArray(JClass("java.lang.Double"))(7)
doubleArray1[0] = double1
doubleArray1[1] = double2
doubleArray1[2] = double3
doubleArray1[3] = double1
doubleArray1[4] = double1
doubleArray1[5] = double2
doubleArray1[6] = double4
openMapRealVector0 = OpenMapRealVector(doubleArray1)
realVector0 = openMapRealVector0.mapSubtract(JDouble(doubleArray1[2]))
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
double5 = openMapRealVector0.cosine(realVector0)
openMapRealVector1 = OpenMapRealVector(doubleArray1)
openMapRealVector2 = OpenMapRealVector(doubleArray1, (-1505.0))
openMapRealVector3 = OpenMapRealVector(openMapRealVector2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(realVector0)

# Test 3023
# --- translated method: test3023 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
double0 = 720.8381054251839
doubleArray0[0] = 720.8381054251839
double1 = Double(4907.3273774027)
double2 = Double(1.0E-12)
double3 = Double(720.8381054251839)
doubleArray1 = JArray(JClass("java.lang.Double"))(0)
openMapRealVector0 = OpenMapRealVector(doubleArray1, 1.0)
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(doubleArray0, arrayRealVector1)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray2 = openMapRealVector1.toArray()
realVector0 = openMapRealVector1.combineToSelf(1.0E-12, 0.0, JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
boolean0 = openMapRealVector1.isInfinite()
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 4 != 0
arrayRealVector2.ebeMultiply(JObject(arrayRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 15412
# --- translated method: test15412 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArray(JClass("java.lang.Double"))(4)
doubleArray0[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[3] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(openMapRealVector0)
int0 = openMapRealVector2.hashCode()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector2.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8351
# --- translated method: test8351 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 31.9884537
doubleArray0[2] = 0.0
doubleArray0[3] = (-2208.13735967)
doubleArray0[6] = 68.77
doubleArray0[5] = 0.0
doubleArray0[6] = 5513.807168514966
doubleArray0[7] = (-513.0674509155587)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
sinc0 = Sinc()
openMapRealVector1 = JObject(openMapRealVector0.map(sinc0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector1.add((RealVector) openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0, 835.652)
openMapRealVector4 = openMapRealVector0.subtract(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector3.getDimension()
openMapRealVector5 = openMapRealVector0.ebeDivide(doubleArray0)
openMapRealVector6 = openMapRealVector3.append(openMapRealVector0)
openMapRealVector7 = OpenMapRealVector(openMapRealVector5, 8)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$6
# map has been modified while iterating
openMapRealVector1.ebeMultiply(doubleArray0)

# Test 6241
# --- translated method: test6241 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 31.9884537
doubleArray0[2] = 0.0
doubleArray0[3] = (-2208.13735967)
doubleArray0[6] = 68.77
doubleArray0[5] = 0.0
doubleArray0[6] = 5513.807168514966
doubleArray0[7] = (-503.8260805925833)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
sinc0 = Sinc()
realVector0 = openMapRealVector0.map(sinc0)
realVector1 = realVector0.add(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector1 = OpenMapRealVector(doubleArray0, 835.652)
openMapRealVector2 = openMapRealVector0.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector1.getDimension()
openMapRealVector3 = openMapRealVector0.ebeDivide(doubleArray0)
openMapRealVector4 = openMapRealVector3.subtract(realVector0)
int1 = openMapRealVector1.getDimension()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector4.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 7888
# --- translated method: test7888 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 31.9884537
doubleArray0[2] = 0.0
doubleArray0[3] = (-2208.13735967)
doubleArray0[4] = 68.77
doubleArray0[5] = 0.0
doubleArray0[6] = 5513.807168514966
openMapRealVector0 = OpenMapRealVector(doubleArray0)
sinc0 = Sinc()
openMapRealVector1 = JObject(openMapRealVector0.map(sinc0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.mapMultiply(0.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0, 1.0E-12)
double0 = openMapRealVector2.getDistance(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector0.subtract(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector4.getDimension()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 4901
# --- translated method: test4901 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 31.9884537
doubleArray0[2] = 0.0
doubleArray0[3] = (-2208.13735967)
doubleArray0[4] = 68.77
doubleArray0[5] = 0.0
doubleArray0[6] = 5513.807168514966
openMapRealVector0 = OpenMapRealVector(doubleArray0)
sinc0 = Sinc()
openMapRealVector1 = JObject(openMapRealVector0.map(sinc0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.mapMultiply(0.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0, 1.0E-12)
openMapRealVector4 = openMapRealVector0.subtract(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector4.getDimension()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3661
# --- translated method: test3661 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 31.9884537
doubleArray0[2] = 0.0
doubleArray0[3] = (-2208.13735967)
doubleArray0[6] = 68.77
doubleArray0[5] = 0.0
doubleArray0[6] = 5513.807168514966
doubleArray0[7] = (-503.8260805925833)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
sinc0 = Sinc()
openMapRealVector1 = JObject(openMapRealVector0.map(sinc0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(doubleArray0, 835.652)
openMapRealVector3 = openMapRealVector0.subtract(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector2.getDimension()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8636
# --- translated method: test8636 ---
openMapRealVector0 = OpenMapRealVector()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
openMapRealVector0.ebeMultiply(JObject(None, JClass("org.apache.commons.math.linear.RealVector")))

# Test 21478
# --- translated method: test21478 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0)
boolean0 = openMapRealVector0.equals(openMapRealVector1)
openMapRealVector2 = OpenMapRealVector(doubleArray0)
openMapRealVector3 = JObject(openMapRealVector2.add((RealVector) openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector4 = openMapRealVector2.append(doubleArray0)
openMapRealVector5 = OpenMapRealVector(openMapRealVector1)
arrayRealVector0 = ArrayRealVector(doubleArray0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector1, openMapRealVector2)
arrayRealVector4 = ArrayRealVector(arrayRealVector3)
arrayRealVector5 = ArrayRealVector(arrayRealVector4, False)
openMapRealVector6 = openMapRealVector3.append(JObject(arrayRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 8 != 2
openMapRealVector6.ebeMultiply(JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))

# Test 22139
# --- translated method: test22139 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 1.0E-12
doubleArray0[2] = 1.0E-12
doubleArray0[3] = 1.0E-12
doubleArray0[5] = 1652.8189512879076
doubleArray1 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(2639.997755705)
doubleArray1[0] = double0
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
arrayRealVector0 = ArrayRealVector(doubleArray1)
arrayRealVector1 = ArrayRealVector(openMapRealVector0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
arrayRealVector4 = ArrayRealVector(arrayRealVector3, False)
int0 = arrayRealVector4.getMinIndex()
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 20395
# --- translated method: test20395 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 1.0E-12
doubleArray0[2] = 1.0E-12
doubleArray0[3] = 1.0E-12
doubleArray0[5] = 1652.8189512879076
doubleArray1 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(2639.997755705)
doubleArray1[0] = double0
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(openMapRealVector0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
arrayRealVector4 = ArrayRealVector(arrayRealVector3, False)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
arrayRealVector3.checkVectorDimensions(arrayRealVector2)
realVector0 = openMapRealVector1.add(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 20364
# --- translated method: test20364 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 1.0E-12
doubleArray0[2] = 1.0E-12
doubleArray0[3] = 1.0E-12
doubleArray0[5] = 1652.8189512879076
doubleArray1 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(2639.997755705)
doubleArray1[0] = double0
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
arrayRealVector0 = ArrayRealVector(doubleArray1)
arrayRealVector1 = ArrayRealVector(openMapRealVector0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
arrayRealVector4 = ArrayRealVector(arrayRealVector3, False)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 21351
# --- translated method: test21351 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 0.011185636328051302
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
boolean0 = openMapRealVector0.equals(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = JObject(openMapRealVector3.add((RealVector) openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector5 = openMapRealVector3.append(doubleArray0)
openMapRealVector6 = OpenMapRealVector(openMapRealVector1)
openMapRealVector7 = openMapRealVector6.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector8 = openMapRealVector2.append(doubleArray0)
openMapRealVector9 = OpenMapRealVector(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector10 = OpenMapRealVector(openMapRealVector9)
doubleArray1 = openMapRealVector10.toArray()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector4.ebeMultiply(JObject(openMapRealVector10, JClass("org.apache.commons.math.linear.RealVector")))

# Test 19510
# --- translated method: test19510 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = 1.0E-12
doubleArray0[2] = 1.0E-12
doubleArray0[3] = 1.0E-12
openMapRealVector1 = openMapRealVector0.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2254
# --- translated method: test2254 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
boolean0 = openMapRealVector0.equals(openMapRealVector1)
double0 = openMapRealVector0.getDistance(doubleArray0)
double1 = openMapRealVector0.getDistance(doubleArray0)
openMapRealVector3 = openMapRealVector2.copy()
int0 = openMapRealVector0.hashCode()
double2 = openMapRealVector3.getL1Distance(doubleArray0)
doubleArray1 = openMapRealVector0.toArray()
openMapRealVector4 = openMapRealVector1.ebeDivide(doubleArray1)
openMapRealVector5 = OpenMapRealVector(openMapRealVector0)
double3 = openMapRealVector4.dotProduct(openMapRealVector1)
inverse0 = Inverse()
openMapRealVector6 = JObject(openMapRealVector1.map(inverse0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector1.set(0.087)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 72
# --- translated method: test72 ---
int0 = 2111
openMapRealVector0 = OpenMapRealVector(2111, 2111)
int1 = 171
doubleArray0 = JArray(JClass("java.lang.Double"))(2)
doubleArray0[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector1 = openMapRealVector0.append(1854.5566)
int2 = 210
# Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
# 2,112 != 2,111
openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 16391
# --- translated method: test16391 ---
doubleArray0 = JArrayJObject((12), JClass("JDouble"))
arrayRealVector0 = ArrayRealVector(doubleArray0)
openMapRealVector0 = OpenMapRealVector(arrayRealVector0)
openMapRealVector0.set((-1592.3011819524932))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 16829
# --- translated method: test16829 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = (-1.0)
doubleArray0[1] = (-1.0)
doubleArray0[2] = (-1439.7449018638324)
doubleArray0[3] = (-866.5142581380591)
doubleArray0[4] = 0.0
doubleArray0[5] = 2282.75
doubleArray0[6] = (-120.858)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double0 = openMapRealVector1.dotProduct(openMapRealVector2)
openMapRealVector3 = openMapRealVector2.unitVector()
openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector1)
openMapRealVector5 = openMapRealVector2.append(0.0)
openMapRealVector6 = openMapRealVector4.ebeMultiply_original(openMapRealVector0)
double1 = openMapRealVector6.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector0.copy()
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.OpenMapSparseIterator()
realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next()
realVector0 = openMapRealVector1.mapMultiply((-866.5142581380591))
openMapRealVector8 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
realVector1 = openMapRealVector8.combine(1.0E-12, (-1864.5), JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
double2 = openMapRealVector7.getMaxValue()
openMapRealVector3.checkIndex(0)
boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext()
boolean1 = openMapRealVector7.isInfinite()
realVector2 = openMapRealVector4.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector1.getLInfDistance(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector9 = openMapRealVector0.ebeDivide(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(realVector2)

# Test 16421
# --- translated method: test16421 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = (-1.0)
doubleArray0[1] = (-1.0)
doubleArray0[2] = (-1439.7449018638324)
doubleArray0[3] = (-866.51426)
doubleArray0[4] = 0.0
doubleArray0[5] = 2282.75
doubleArray0[6] = (-120.858)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double0 = openMapRealVector1.dotProduct(openMapRealVector2)
openMapRealVector3 = openMapRealVector2.unitVector()
openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector1)
openMapRealVector5 = openMapRealVector4.ebeMultiply_original(openMapRealVector0)
openMapRealVector6 = openMapRealVector5.subtract(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector5.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector0.copy()
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.OpenMapSparseIterator()
openMapRealVector1.setSubVector(0, JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next()
realVector0 = openMapRealVector1.mapMultiply((-866.51426))
openMapRealVector8 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
double2 = openMapRealVector7.getMaxValue()
openMapRealVector3.checkIndex(0)
boolean0 = openMapRealVector7.isInfinite()
double3 = openMapRealVector3.getL1Norm()
realVector1 = openMapRealVector4.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double4 = openMapRealVector1.getLInfDistance(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector9 = openMapRealVector0.ebeDivide(doubleArray0)
openMapRealVector10 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(realVector1)

# Test 16162
# --- translated method: test16162 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = (-1.0)
doubleArray0[1] = (-1.0)
doubleArray0[2] = (-1439.7449018638324)
doubleArray0[3] = (-866.5142581380591)
doubleArray0[4] = 0.0
doubleArray0[5] = 2282.75
doubleArray0[6] = (-120.858)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double0 = openMapRealVector1.dotProduct(openMapRealVector2)
openMapRealVector3 = openMapRealVector2.unitVector()
openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector1)
openMapRealVector5 = openMapRealVector2.append(0.0)
openMapRealVector6 = openMapRealVector4.ebeMultiply_original(openMapRealVector0)
double1 = openMapRealVector6.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector0.copy()
realVector0 = openMapRealVector7.combineToSelf(7.549789948768648E-8, (-120.858), JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.OpenMapSparseIterator()
realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next()
realVector1 = openMapRealVector1.mapMultiply((-866.5142581380591))
openMapRealVector8 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
double2 = openMapRealVector7.getMaxValue()
openMapRealVector3.checkIndex(0)
boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext()
boolean1 = openMapRealVector7.isInfinite()
realVector2 = openMapRealVector4.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector1.getLInfDistance(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector9 = openMapRealVector0.ebeDivide(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(realVector2)

# Test 3942
# --- translated method: test3942 ---
doubleArray0 = JArrayJObject((18), JClass("JDouble"))
doubleArray0[0] = 4.449022482034839E9
doubleArray0[1] = 8.809944349796622
doubleArray0[2] = 0.9996950644069149
openMapRealVector0 = OpenMapRealVector(doubleArray0, 8.809944349796622)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract(0.9996950644069149), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = JObject(openMapRealVector0.mapDivideToSelf(8.809944349796622), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double0 = openMapRealVector2.getLInfDistance(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector0.unitize()
openMapRealVector4 = openMapRealVector1.add(openMapRealVector3)
openMapRealVector2.checkVectorDimensions(openMapRealVector0)
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector1.OpenMapSparseIterator()
boolean0 = openMapRealVector2.isNaN()
openMapRealVector5 = JObject(openMapRealVector0.mapMultiplyToSelf((-11.579929889)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector6 = openMapRealVector3.subtract(openMapRealVector5)
sigmoid0 = Sigmoid(1.0E-12, 0.9996950644069149)
univariateRealFunction0 = sigmoid0.derivative()
openMapRealVector7 = JObject(openMapRealVector0.mapToSelf(univariateRealFunction0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector8 = openMapRealVector0.ebeDivide(doubleArray0)
openMapRealVector9 = openMapRealVector8.mapAddToSelf(271)
double1 = openMapRealVector2.dotProduct(openMapRealVector0)
openMapRealVector10 = openMapRealVector0.projection(doubleArray0)
double2 = openMapRealVector10.getDistance(doubleArray0)
int0 = openMapRealVector10.hashCode()
openMapRealVector11 = OpenMapRealVector(271, 293, 293)
double3 = openMapRealVector9.getDistance(openMapRealVector11)
openMapRealVector12 = JObject(openMapRealVector8.projection((RealVector) openMapRealVector9), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector13 = openMapRealVector8.add(openMapRealVector2)
boolean1 = openMapRealVector9.isInfinite()
doubleArray1 = openMapRealVector0.toArray()
double4 = openMapRealVector13.dotProduct(openMapRealVector0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector9.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2233
# --- translated method: test2233 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = (-1.0)
doubleArray0[1] = 0.0
doubleArray0[2] = (-1439.7449018638324)
doubleArray0[3] = (-866.5142581380591)
doubleArray0[4] = 0.0
doubleArray0[5] = 2282.753399819889
doubleArray0[6] = (-120.858)
doubleArray0[7] = (-1644.7057097472)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double0 = openMapRealVector1.dotProduct(openMapRealVector2)
openMapRealVector3 = openMapRealVector2.unitVector()
openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector1)
openMapRealVector5 = openMapRealVector4.ebeMultiply_original(openMapRealVector0)
double1 = openMapRealVector5.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector6 = openMapRealVector0.copy()
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.OpenMapSparseIterator()
openMapRealVector1.setSubVector(0, JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next()
double2 = openMapRealVector6.getMaxValue()
openMapRealVector3.checkIndex(0)
boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext()
boolean1 = openMapRealVector6.isInfinite()
realVector0 = openMapRealVector4.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector1.getLInfDistance(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
double4 = openMapRealVector0.getEntry(0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector1.ebeMultiply(realVector0)

# Test 19505
# --- translated method: test19505_dup1 ---
double0 = Double((-1603.67796857))
doubleArray0 = JArray(JClass("java.lang.Double"))(5)
doubleArray0[0] = double0
doubleArray0[1] = doubleArray0[0]
doubleArray0[2] = double0
doubleArray0[3] = double0
doubleArray0[4] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1.997844754509471E-9)
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, False)
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
realVector0 = openMapRealVector1.add(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
boolean0 = openMapRealVector1.isNaN()
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = openMapRealVector0.mapAdd((-1603.67796857))
openMapRealVector4 = JObject(openMapRealVector0.add((RealVector) openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = JArrayJObject((9), JClass("JDouble"))
doubleArray1[0] = 1.0E-12
doubleArray1[1] = (-350.2)
openMapRealVector5 = OpenMapRealVector(doubleArray0, 1.0E-12)
openMapRealVector6 = openMapRealVector2.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray2 = JArrayJObject((4), JClass("JDouble"))
doubleArray2[0] = (-350.2)
doubleArray2[1] = 1.0E-12
doubleArray1[8] = 1.0E-12
doubleArray2[3] = 1814.0758
openMapRealVector7 = OpenMapRealVector(doubleArray2, (-350.2))
double1 = openMapRealVector7.getLInfDistance(doubleArray2)
openMapRealVector8 = openMapRealVector4.append(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector8.hashCode()
openMapRealVector9 = OpenMapRealVector((-1252))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
openMapRealVector0.ebeMultiply(JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
