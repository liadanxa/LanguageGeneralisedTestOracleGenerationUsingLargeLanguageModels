# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_49\PassingTests.java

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

# Test 3065
# --- translated method: test3065 ---
openMapRealVector0 = OpenMapRealVector(938)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector0.getDistance(openMapRealVector1)
realVector0 = openMapRealVector1.combineToSelf(JDouble(938), 1342.8280608039427, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.hashCode()
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8765
# --- translated method: test8765 ---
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
doubleArray0[5] = double3
double5 = Double(JDouble(doubleArray0[5]))
doubleArray0[6] = double5
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAdd(0)
openMapRealVector0.unitize()
realMatrix0 = openMapRealVector0.outerProduct(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray1 = JArrayJObject((9), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray1[1] = 718.0
doubleArray1[2] = JDouble(doubleArray0[2])
doubleArray1[3] = 1.0E-12
doubleArray1[4] = JDouble(0)
doubleArray1[5] = JDouble(doubleArray0[4])
doubleArray1[6] = 1.0
doubleArray1[3] = JDouble(doubleArray0[5])
arrayRealVector0 = ArrayRealVector(doubleArray1)
boolean0 = openMapRealVector1.isDefaultValue(JDouble(doubleArray0[6]))
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 6213
# --- translated method: test6213 ---
openMapRealVector0 = OpenMapRealVector(124)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract((-1420.3111)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(1.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
ulp0 = Ulp()
doubleArray0 = openMapRealVector1.toArray()
openMapRealVector3 = JObject(openMapRealVector1.map(ulp0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector0.set(0.0)
openMapRealVector4 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 4645
# --- translated method: test4645 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(0.0)
doubleArray0[0] = double0
double1 = Double(JDouble(doubleArray0[0]))
doubleArray0[1] = double1
openMapRealVector0 = OpenMapRealVector(doubleArray0, JDouble(doubleArray0[0]))
doubleArray1 = openMapRealVector0.toArray()
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.add(openMapRealVector1)
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 507
# --- translated method: test507 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(0.0)
doubleArray0[0] = double0
double1 = Double(JDouble(doubleArray0[0]))
doubleArray0[1] = double1
openMapRealVector0 = OpenMapRealVector(doubleArray0, JDouble(doubleArray0[0]))
doubleArray1 = openMapRealVector0.toArray()
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.add(openMapRealVector1)
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 7674
# --- translated method: test7674 ---
openMapRealVector0 = OpenMapRealVector(32, 587, 32)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(32)
double0 = openMapRealVector2.getDistance(openMapRealVector1)
openMapRealVector3 = JObject(openMapRealVector2.combineToSelf(JDouble(32), 1.8046576215357955, (RealVector) openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 2702.66
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
doubleArray1 = JArray(JClass("java.lang.Double"))(8)
doubleArray1[0] = JObject(2702.66, JClass("java.lang.Double"))
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[4] = JObject(2702.66, JClass("java.lang.Double"))
openMapRealVector5 = OpenMapRealVector(doubleArray0)
openMapRealVector6 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 6163
# --- translated method: test6163 ---
openMapRealVector0 = OpenMapRealVector(32, 587, 32)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(32)
double0 = openMapRealVector2.getDistance(openMapRealVector1)
openMapRealVector3 = JObject(openMapRealVector2.combineToSelf(JDouble(32), 1.8046576215357955, (RealVector) openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 2702.66
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
openMapRealVector4.setEntry(32, 61.0)
doubleArray1 = JArray(JClass("java.lang.Double"))(8)
doubleArray1[0] = JObject(2702.66, JClass("java.lang.Double"))
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[4] = JObject(2702.66, JClass("java.lang.Double"))
openMapRealVector5 = OpenMapRealVector(doubleArray0)
openMapRealVector6 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8972
# --- translated method: test8972 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 2300.3059508073
doubleArray0[1] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
boolean0 = openMapRealVector1.isInfinite()
openMapRealVector2 = openMapRealVector0.ebeMultiply_original(openMapRealVector1)
double0 = openMapRealVector0.getL1Norm()
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = OpenMapRealVector()
openMapRealVector5 = openMapRealVector2.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector_OpenMapEntry0 = openMapRealVector0.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
openMapRealVector6 = OpenMapRealVector(doubleArray0)
openMapRealVector7 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))

# Test 5906
# --- translated method: test5906 ---
openMapRealVector0 = OpenMapRealVector(608, 587, 608)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double0 = Double(587)
doubleArray0 = JArray(JClass("java.lang.Double"))(9)
doubleArray0[0] = double0
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[4] = JObject(1.0E-12, JClass("java.lang.Double"))
double1 = Double(587)
doubleArray0[5] = double1
doubleArray0[6] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[7] = double0
doubleArray0[8] = double0
openMapRealVector2 = OpenMapRealVector(doubleArray0, (-0.09088450866185192))
int0 = openMapRealVector2.hashCode()
openMapRealVector3 = OpenMapRealVector(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = JObject(openMapRealVector3.mapSubtractToSelf(1.0E-12), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
openMapRealVector5 = openMapRealVector1.append(doubleArray1)
openMapRealVector6 = OpenMapRealVector(openMapRealVector1, 286)
openMapRealVector7 = OpenMapRealVector(doubleArray1)
openMapRealVector8 = JObject(openMapRealVector3.projection((RealVector) openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector9 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9178
# --- translated method: test9178 ---
openMapRealVector0 = OpenMapRealVector()
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 7752
# --- translated method: test7752 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 2300.3059508073
doubleArray0[1] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
boolean0 = openMapRealVector1.isInfinite()
openMapRealVector2 = openMapRealVector0.ebeMultiply_original(openMapRealVector1)
double0 = openMapRealVector0.getL1Norm()
iterator0 = openMapRealVector2.sparseIterator()
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.OpenMapSparseIterator()
realVector0 = openMapRealVector1.mapSubtract(1.0E-12)
realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next()
boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext()
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 4644
# --- translated method: test4644 ---
openMapRealVector0 = OpenMapRealVector(608, 587, 608)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double0 = Double(587)
doubleArray0 = JArray(JClass("java.lang.Double"))(9)
doubleArray0[0] = double0
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[4] = JObject(1.0E-12, JClass("java.lang.Double"))
double1 = Double(587)
doubleArray0[5] = double1
doubleArray0[6] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[7] = double0
doubleArray0[8] = double0
openMapRealVector2 = OpenMapRealVector(doubleArray0, (-0.09088450866185192))
int0 = openMapRealVector2.hashCode()
openMapRealVector3 = OpenMapRealVector(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = JObject(openMapRealVector3.mapSubtractToSelf(1.0E-12), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
openMapRealVector5 = openMapRealVector1.append(doubleArray1)
openMapRealVector6 = OpenMapRealVector(openMapRealVector1, 286)
openMapRealVector7 = OpenMapRealVector(doubleArray1)
openMapRealVector8 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2845
# --- translated method: test2845 ---
openIntToDoubleHashMap0 = OpenIntToDoubleHashMap()
openIntToDoubleHashMap1 = OpenIntToDoubleHashMap()
double0 = openIntToDoubleHashMap1.put(250, 0.0)
openIntToDoubleHashMap_Iterator0 = openIntToDoubleHashMap0.iterator()
double1 = openIntToDoubleHashMap1.put(0, 1.3142483127013853)
double2 = openIntToDoubleHashMap1.remove(0)
openIntToDoubleHashMap_Iterator1 = openIntToDoubleHashMap1.iterator()
openIntToDoubleHashMap2 = OpenIntToDoubleHashMap()
double3 = openIntToDoubleHashMap2.put(111, Double.NaN)
openIntToDoubleHashMap3 = OpenIntToDoubleHashMap(250)
double4 = openIntToDoubleHashMap3.remove(0)
double5 = openIntToDoubleHashMap2.get(111)
openIntToDoubleHashMap4 = OpenIntToDoubleHashMap((-802.4773691))
openIntToDoubleHashMap5 = OpenIntToDoubleHashMap(351.54032)
openIntToDoubleHashMap6 = OpenIntToDoubleHashMap(Double.NaN)
boolean0 = openIntToDoubleHashMap6.containsKey(250)
openIntToDoubleHashMap_Iterator1.advance()
doubleArray0 = JArray(JClass("java.lang.Double"))(3)
double6 = Double(250)
doubleArray0[0] = double6
double7 = Double((-3797.1))
doubleArray0[1] = double7
double8 = Double(Double.NaN)
doubleArray0[2] = double8
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2519
# --- translated method: test2519 ---
object0 = Object()
openMapRealVector0 = OpenMapRealVector(608, 608)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0, 608)
log0 = Log()
realVector0 = openMapRealVector0.mapToSelf(log0)
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(608)
doubleArray0[1] = (-1275.924278561)
doubleArray0[2] = JDouble(2040)
doubleArray0[3] = 1.0E-12
doubleArray0[4] = JDouble(2040)
doubleArray0[5] = 1.0E-12
doubleArray0[6] = 1.0E-12
doubleArray0[7] = 1.0E-12
openMapRealVector2 = openMapRealVector0.append(doubleArray0)
openMapRealVector3 = OpenMapRealVector(openMapRealVector0, 286)
openMapRealVector4 = OpenMapRealVector(doubleArray0)
openMapRealVector5 = openMapRealVector0.ebeMultiply(realVector0)

# Test 1838
# --- translated method: test1838 ---
openMapRealVector0 = OpenMapRealVector(2)
openMapRealVector1 = OpenMapRealVector(2, 2)
openMapRealVector2 = OpenMapRealVector(2, 2008)
openMapRealVector3 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
object0 = Object()
boolean0 = openMapRealVector3.equals(object0)
double0 = Double((-3593.9))
realVector0 = openMapRealVector0.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector0.ebeMultiply(realVector0)

# Test 14732
# --- translated method: test14732 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2051.0346)
openMapRealVector1 = OpenMapRealVector(32)
openMapRealVector2 = openMapRealVector1.mapAddToSelf(1.0E-12)
openMapRealVector2.unitize()
openMapRealVector3 = OpenMapRealVector((-1869), 1.0E-12)
openMapRealVector4 = openMapRealVector0.append(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4.setSubVector(32, doubleArray0)
openMapRealVector5 = OpenMapRealVector(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector6 = openMapRealVector4.ebeMultiply(JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12611
# --- translated method: test12611 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = openMapRealVector0.unitVector()
realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
openMapRealVector3 = openMapRealVector2.mapAdd(608.7792565984)
boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext()
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
arrayRealVector4 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector5 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
openMapRealVector4 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 6079
# --- translated method: test6079 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[1] = 92.1
openMapRealVector0 = OpenMapRealVector(doubleArray0, 92.1)
openMapRealVector1 = JObject(openMapRealVector0.combineToSelf(0.0, (-8.0E298), doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
arrayRealVector0 = JObject(openMapRealVector1.add(doubleArray0), JClass("org.apache.commons.math.linear.ArrayRealVector"))
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2503
# --- translated method: test2503 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray1 = JArrayJObject((2), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray1[1] = (-1.0)
double0 = (-1726.35204625)
openMapRealVector0 = OpenMapRealVector(doubleArray1, (-1726.35204625))
openMapRealVector1 = openMapRealVector0.mapAdd(1316.0)
realVector0 = openMapRealVector1.add(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector0.getL1Norm()
arrayRealVector0 = ArrayRealVector(doubleArray1, doubleArray0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, doubleArray1)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1571
# --- translated method: test1571 ---
doubleArray0 = JArrayJObject((15), JClass("JDouble"))
doubleArray0[0] = 1.0
doubleArray0[2] = 0.0
doubleArray0[3] = (-431.33741792956187)
openMapRealVector0 = OpenMapRealVector(doubleArray0, (-431.33741792956187))
openMapRealVector1 = JObject(openMapRealVector0.mapMultiplyToSelf((-431.33741792956187)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.combineToSelf(0.0952233225107193, (-8.0E298), doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 1.0
openMapRealVector3 = openMapRealVector0.ebeMultiply_original(openMapRealVector2)
openMapRealVector4 = JObject(openMapRealVector0.projection((RealVector) openMapRealVector3), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1[1] = 0.0
double0 = openMapRealVector3.getNorm()
int0 = 31
openMapRealVector5 = OpenMapRealVector(31, 13, 1971.619)
openMapRealVector6 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1221
# --- translated method: test1221 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector()
openMapRealVector1 = OpenMapRealVector(0, 1559, (-1945.12178735))
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 18677
# --- translated method: test18677 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9914
# --- translated method: test9914_dup1 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(38)
doubleArray0[1] = JDouble(38)
doubleArray0[2] = JDouble(38)
doubleArray0[3] = JDouble(38)
doubleArray0[4] = JDouble(38)
doubleArray0[5] = JDouble(38)
doubleArray0[6] = JDouble(38)
doubleArray0[7] = JDouble(38)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 38.0)
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3871
# --- translated method: test3871 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = JDouble(0)
doubleArray0[1] = JDouble(0)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2877
# --- translated method: test2877 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 742
# --- translated method: test742 ---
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
doubleArray1[3] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12719
# --- translated method: test12719 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1553.1)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract(1553.1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
iterator0 = openMapRealVector0.iterator()
openMapRealVector2 = OpenMapRealVector(doubleArray0)
double0 = openMapRealVector0.dotProduct(openMapRealVector2)
floor0 = Floor()
openMapRealVector3 = openMapRealVector2.ebeMultiply_original(openMapRealVector0)
openMapRealVector4 = openMapRealVector3.mapAdd(1.0E-12)
openMapRealVector5 = openMapRealVector0.copy()
openMapRealVector6 = JObject(openMapRealVector0.projection((RealVector) openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double1 = Double(1.0E-12)
int0 = openMapRealVector4.hashCode()
double2 = Double(1.0E-12)
openMapRealVector7 = openMapRealVector1.unitVector()
openMapRealVector8 = OpenMapRealVector(openMapRealVector1)
openMapRealVector9 = JObject(openMapRealVector5.mapSubtractToSelf((-1293.4655870207018)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double3 = openMapRealVector2.getSparsity()
openMapRealVector10 = openMapRealVector1.projection(doubleArray0)
openMapRealMatrix0 = JObject(openMapRealVector2.outerProduct((RealVector) openMapRealVector9), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector11 = openMapRealVector0.append(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
double4 = openMapRealVector2.getLInfDistance(doubleArray0)
openMapRealVector12 = openMapRealVector7.mapAdd(1.0E-12)
openMapRealVector13 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector10, JClass("org.apache.commons.math.linear.RealVector")))

# Test 12713
# --- translated method: test12713 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1553.1)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract(1553.1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
iterator0 = openMapRealVector0.iterator()
openMapRealVector2 = OpenMapRealVector(doubleArray0)
double0 = openMapRealVector0.dotProduct(openMapRealVector2)
floor0 = Floor()
openMapRealVector3 = openMapRealVector2.ebeMultiply_original(openMapRealVector0)
openMapRealVector4 = openMapRealVector3.mapAdd(1.0E-12)
openMapRealVector5 = openMapRealVector0.copy()
openMapRealVector6 = JObject(openMapRealVector0.projection((RealVector) openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector7 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8257
# --- translated method: test8257 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
realVector0 = openMapRealVector0.mapSubtractToSelf(0)
double0 = Double(0.19999954120254515)
double1 = Double(1.0E-12)
int0 = openMapRealVector0.getMaxIndex()
openMapRealVector0.set(62)
openMapRealVector1 = openMapRealVector0.append(doubleArray0)
double2 = openMapRealVector1.getL1Norm()
double3 = Double((-2464.9485461))
openMapRealVector1.setSubVector(61, realVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply_original(realVector0)
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[0] = (-2464.9485461)
openMapRealVector3 = openMapRealVector1.mapAdd(1.0E-12)
openMapRealVector4 = OpenMapRealVector(doubleArray1, 0.19999954120254515)
openMapRealVector5 = openMapRealVector0.ebeMultiply(realVector0)

# Test 5253
# --- translated method: test5253 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1553.1)
realVector0 = openMapRealVector0.mapSubtract(1553.1)
iterator0 = openMapRealVector0.iterator()
openMapRealVector1 = OpenMapRealVector(doubleArray0)
double0 = openMapRealVector0.dotProduct(openMapRealVector1)
floor0 = Floor()
openMapRealVector2 = openMapRealVector1.ebeMultiply_original(openMapRealVector0)
openMapRealVector3 = openMapRealVector2.mapAdd(1.0E-12)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realVector1 = openMapRealVector3.combine(1.0E-12, 2296.65135356247, JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector0.copy()
openMapRealVector5 = OpenMapRealVector(doubleArray0, 1.0E-12)
openMapRealVector6 = openMapRealVector4.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3688
# --- translated method: test3688 ---
int0 = 62
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
openMapRealVector1 = openMapRealVector0.projection(doubleArray0)
openMapRealVector2 = openMapRealVector0.subtract(openMapRealVector1)
openMapRealVector0.setSubVector(0, doubleArray0)
int1 = 1165
openMapRealVector3 = OpenMapRealVector(0, 1165)
double0 = openMapRealVector1.dotProduct(openMapRealVector0)
openMapRealVector4 = OpenMapRealVector(doubleArray0)
double1 = openMapRealVector3.getL1Distance(openMapRealVector4)
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext()
openMapRealVector5 = OpenMapRealVector(doubleArray0)
boolean2 = openMapRealVector5.isInfinite()
double2 = openMapRealVector0.getEntry(0)
double3 = openMapRealVector4.getLInfDistance(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector6 = openMapRealVector4.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1689
# --- translated method: test1689 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(0.0)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
double1 = Double(1.0E-12)
double2 = Double(1862.9603428620887)
double3 = Double(JDouble(doubleArray0[0]))
double4 = Double(36.99506)
openMapRealVector1 = openMapRealVector0.mapAdd(0.0)
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 531
# --- translated method: test531 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
openMapRealVector1 = openMapRealVector0.projection(doubleArray0)
openMapRealVector0.setSubVector(0, doubleArray0)
openMapRealVector2 = OpenMapRealVector(0, 1165)
double0 = openMapRealVector1.dotProduct(openMapRealVector0)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
double1 = openMapRealVector2.getL1Distance(openMapRealVector3)
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext()
openMapRealVector4 = OpenMapRealVector(doubleArray0)
boolean2 = openMapRealVector4.isInfinite()
double2 = openMapRealVector0.getEntry(0)
openMapRealVector5 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 10072
# --- translated method: test10072 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 720.8381054251839
double0 = Double(720.8381054251839)
double1 = Double(720.8381054251839)
double2 = Double(720.8381054251839)
double3 = Double(720.8381054251839)
double4 = Double(720.8381054251839)
doubleArray1 = JArray(JClass("java.lang.Double"))(5)
doubleArray1[0] = double1
double5 = Double.valueOf(720.8381054251839)
doubleArray1[1] = double5
doubleArray1[2] = double0
doubleArray1[3] = JObject(720.8381054251839, JClass("java.lang.Double"))
doubleArray1[4] = double3
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
double6 = openMapRealVector1.getL1Norm()
double7 = openMapRealVector1.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 4106
# --- translated method: test4106 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(6)
double0 = Double(0.0)
doubleArray0[0] = double0
double1 = Double(0.0)
doubleArray0[1] = double1
double2 = Double(0.0)
doubleArray0[2] = double2
double3 = Double(1.0)
doubleArray0[3] = double3
double4 = Double(JDouble(doubleArray0[3]))
doubleArray0[4] = double4
double5 = Double((-2556.5626))
doubleArray0[5] = double5
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2389
# --- translated method: test2389 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = (-1.0)
doubleArray0[1] = 8169132.319096361
doubleArray0[2] = 2094.0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1861.486459527787)
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(arrayRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1063
# --- translated method: test1063 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(74.157300959)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector0.getDistance(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double2 = openMapRealVector0.getDistance(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8734
# --- translated method: test8734 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[0] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector4 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8726
# --- translated method: test8726 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.getMinIndex()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[2] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector4 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8584
# --- translated method: test8584 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = 5513.807168514966
doubleArray1[1] = 31.9884537
doubleArray1[3] = (-2208.13735967)
doubleArray1[4] = (-2208.13735967)
doubleArray1[5] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray1)
sinc0 = Sinc()
realVector0 = openMapRealVector0.mapMultiply((-344.069597063681))
openMapRealVector1 = openMapRealVector0.subtract(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.getDimension()
openMapRealVector2 = openMapRealVector0.ebeMultiply(realVector0)

# Test 8158
# --- translated method: test8158 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[2] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector4 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 4569
# --- translated method: test4569 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[2] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector4 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3361
# --- translated method: test3361 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[0] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector4 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2993
# --- translated method: test2993 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.getMinIndex()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[2] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector4 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 5559
# --- translated method: test5559 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(3)
double0 = Double((-1141.38))
doubleArray0[0] = double0
double1 = Double((-1141.38))
doubleArray0[1] = double1
double2 = Double(5.5682249974119644E-5)
doubleArray0[2] = double2
openMapRealVector0 = OpenMapRealVector(doubleArray0, JDouble(doubleArray0[2]))
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.subtract(openMapRealVector1)
doubleArray1 = JArrayJObject((3), JClass("JDouble"))
doubleArray1[0] = 1.0E-12
doubleArray1[1] = JDouble(doubleArray0[0])
doubleArray1[2] = 5.5682249974119644E-5
openMapRealVector3 = openMapRealVector2.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.getDimension()
openMapRealVector4 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 19878
# --- translated method: test19878 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0)
openMapRealVector2 = JObject(openMapRealVector1.combine((-1820.2), 2204.68, (RealVector) openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = openMapRealVector0.copy()
openMapRealVector5 = JObject(openMapRealVector3.add((RealVector) openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector6 = openMapRealVector3.append(doubleArray0)
openMapRealVector7 = OpenMapRealVector(openMapRealVector2)
openMapRealVector8 = openMapRealVector7.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = OpenMapRealVector.DEFAULT_ZERO_TOLERANCE
openMapRealVector9 = OpenMapRealVector(doubleArray0)
openMapRealVector10 = OpenMapRealVector(doubleArray0)
openMapRealVector11 = openMapRealVector0.unitVector()
openMapRealVector12 = JObject(realVector0.add((RealVector) openMapRealVector10), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector13 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector12, JClass("org.apache.commons.math.linear.RealVector")))

# Test 19505
# --- translated method: test19505 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, 0.0)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector()
boolean0 = openMapRealVector2.equals(openMapRealVector3)
openMapRealVector4 = OpenMapRealVector(doubleArray0)
openMapRealVector5 = JObject(openMapRealVector0.add((RealVector) openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector6 = openMapRealVector5.subtract(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector2.append(doubleArray0)
openMapRealVector8 = OpenMapRealVector(openMapRealVector0)
openMapRealVector9 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 22428
# --- translated method: test22428 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
double0 = Double((-1447.946138))
doubleArray1 = JArray(JClass("java.lang.Double"))(6)
doubleArray1[0] = double0
doubleArray1[1] = double0
doubleArray1[2] = doubleArray1[1]
doubleArray1[3] = double0
doubleArray1[4] = doubleArray1[1]
doubleArray1[5] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray1)
arrayRealVector0 = ArrayRealVector(doubleArray0)
arrayRealVector1 = JObject(arrayRealVector0.ebeMultiply((RealVector) openMapRealVector0), JClass("org.apache.commons.math.linear.ArrayRealVector"))

# Test 22843
# --- translated method: test22843 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
double0 = Double(1.0E-6)
doubleArray1 = JArray(JClass("java.lang.Double"))(6)
doubleArray1[0] = double0
doubleArray1[1] = double0
doubleArray1[2] = doubleArray1[1]
doubleArray1[3] = double0
doubleArray1[4] = doubleArray1[0]
doubleArray1[5] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray1)
doubleArray2 = openMapRealVector0.getData()
iterator0 = openMapRealVector0.sparseIterator()
arrayRealVector0 = ArrayRealVector(doubleArray0)
arrayRealVector1 = JObject(arrayRealVector0.ebeMultiply((RealVector) openMapRealVector0), JClass("org.apache.commons.math.linear.ArrayRealVector"))

# Test 17878
# --- translated method: test17878 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0)
openMapRealVector2 = JObject(openMapRealVector1.combine((-1820.2), 2204.68, (RealVector) openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = openMapRealVector0.copy()
openMapRealVector5 = JObject(openMapRealVector3.add((RealVector) openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector6 = openMapRealVector3.append(doubleArray0)
openMapRealVector7 = OpenMapRealVector(openMapRealVector2)
openMapRealVector8 = openMapRealVector7.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = OpenMapRealVector.DEFAULT_ZERO_TOLERANCE
openMapRealVector9 = OpenMapRealVector(doubleArray0)
openMapRealVector10 = OpenMapRealVector(doubleArray0)
openMapRealVector11 = JObject(realVector0.add((RealVector) openMapRealVector10), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector12 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector11, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2352
# --- translated method: test2352 ---
double0 = Double(220)
double1 = Double(2814.122884)
double2 = Double((-18))
double3 = Double(414.37092371)
double4 = Double(3294198.0)
double5 = Double(2814.122884)
doubleArray0 = JArray(JClass("java.lang.Double"))(9)
doubleArray0[0] = double2
doubleArray0[1] = double2
doubleArray0[2] = double3
doubleArray0[3] = double3
double6 = Double(2814.122884)
doubleArray0[4] = double6
double7 = Double(414.37092371)
doubleArray0[5] = double7
doubleArray0[6] = double1
doubleArray0[7] = double3
doubleArray0[8] = double5
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1914
# --- translated method: test1914 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0)
boolean0 = openMapRealVector0.equals(openMapRealVector1)
double0 = openMapRealVector0.getDistance(doubleArray0)
realVector1 = openMapRealVector0.mapSubtract(1.1730463525082348E-7)
openMapRealVector2 = openMapRealVector0.mapAddToSelf(1936.17)
openMapRealVector3 = openMapRealVector0.ebeMultiply(doubleArray0)

# Test 1579
# --- translated method: test1579 ---
int0 = (-16)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = JDouble((-16))
doubleArray0[1] = JDouble((-16))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf((-308.615))
realVector0 = None
openMapRealVector2 = OpenMapRealVector(doubleArray0, (-16.0))
openMapRealVector3 = OpenMapRealVector(openMapRealVector2)
openMapRealVector4 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1212
# --- translated method: test1212 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(718.53547162)
openMapRealVector2 = OpenMapRealVector(5, 5, 1.0)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 1090
# --- translated method: test1090 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
double0 = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(2085.45)
realVector0 = None
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 719
# --- translated method: test719 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(718.53547162)
int0 = 5
openMapRealVector2 = OpenMapRealVector(5, 5, 1.0)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 6106
# --- translated method: test6106 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = 247.047859
doubleArray0[1] = 247.047859
openMapRealVector0 = OpenMapRealVector(doubleArray0, 247.047859)
acos0 = Acos()
double0 = acos0.value(247.047859)
openMapRealVector1 = JObject(openMapRealVector0.map(acos0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.mapSubtract(247.047859), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double1 = openMapRealVector1.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = openMapRealVector0.append(openMapRealVector1)
openMapRealVector4 = JObject(openMapRealVector1.mapSubtractToSelf(0.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = openMapRealVector0.toArray()
openMapRealVector5 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3256
# --- translated method: test3256 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = 247.047859
doubleArray0[1] = 2841.21988
doubleArray0[2] = 2841.21988
doubleArray0[3] = 584.816204569
doubleArray0[4] = (-1468.8805194526974)
doubleArray0[5] = (-395.176374387375)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1875.05171688299)
acos0 = Acos()
double0 = acos0.value(247.047859)
realVector0 = openMapRealVector0.map(acos0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
int0 = openMapRealVector0.getMinIndex()
openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.OpenMapSparseIterator()
boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext()
openMapRealVector1 = openMapRealVector0.ebeMultiply(realVector0)

# Test 2912
# --- translated method: test2912 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = (-1294.016266386546)
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.6
doubleArray0[4] = 1007.33759
doubleArray0[5] = (-898.6172148219)
doubleArray0[6] = 1.501450012019846
doubleArray0[7] = (-2133.0)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1.501450012019846)
openMapRealVector1 = openMapRealVector0.ebeMultiply(doubleArray0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(doubleArray0)

# Test 1228
# --- translated method: test1228 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double((-1090.37275994))
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.copy()
openMapRealVector2 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector0.getL1Distance(openMapRealVector1)
doubleArray1 = openMapRealVector2.getData()
double2 = openMapRealVector2.getDistance(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector2.cosine(doubleArray1)
openMapRealVector3 = openMapRealVector1.mapAdd(1126.524762)
double4 = openMapRealVector3.dotProduct(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector3)
double5 = openMapRealVector4.getNorm()
doubleArray2 = openMapRealVector4.toArray()
double6 = openMapRealVector3.getL1Distance(doubleArray1)
realVector0 = openMapRealVector1.add(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector2.subtract(doubleArray1)
realVector1 = openMapRealVector4.mapSubtract(1.0)
double7 = openMapRealVector0.dotProduct(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector6 = openMapRealVector1.append(openMapRealVector5)
realVector2 = openMapRealVector6.mapSubtractToSelf(1.0)
doubleArray3 = openMapRealVector3.toArray()
openMapRealVector7 = openMapRealVector0.ebeMultiply(realVector0)

# Test 1174
# --- translated method: test1174 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = (-1294.016266386546)
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.625
doubleArray0[4] = 1007.33759
doubleArray0[5] = (-898.6172148219)
doubleArray0[6] = 0.0
doubleArray0[7] = (-2133.0)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 0.0)
openMapRealVector1 = openMapRealVector0.ebeMultiply(doubleArray0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(doubleArray0)

# Test 1024
# --- translated method: test1024 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector0.dotProduct(openMapRealVector1)
double1 = openMapRealVector1.getL1Distance(openMapRealVector0)
realVector0 = openMapRealVector0.mapSubtract(0.1428571343421936)
double2 = openMapRealVector1.dotProduct(realVector0)
openMapRealVector2 = OpenMapRealVector()
realVector1 = openMapRealVector1.mapSubtractToSelf((-3210.60286098))
doubleArray1 = openMapRealVector1.toArray()
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3765
# --- translated method: test3765 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0, (-1883.25289))
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
double0 = openMapRealVector1.getNorm()
openMapRealVector2 = openMapRealVector0.mapAdd(0.0)
realVector0 = openMapRealVector0.mapDivideToSelf(1218.077747364)
openMapRealVector3 = openMapRealVector2.mapAddToSelf(1600.0)
openMapRealVector4 = openMapRealVector0.mapAddToSelf(0.14285714285714285)
doubleArray1 = JArray(JClass("java.lang.Double"))(6)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
double1 = Double(1.0E-12)
doubleArray1[3] = double1
doubleArray1[4] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[5] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector5 = OpenMapRealVector(doubleArray1, JDouble(doubleArray1[2]))
double2 = openMapRealVector5.getLInfNorm()
double3 = openMapRealVector5.getLInfNorm()
openMapRealVector6 = OpenMapRealVector(openMapRealVector3)
openMapRealVector7 = openMapRealVector0.ebeMultiply_original(openMapRealVector4)
openMapRealVector8 = OpenMapRealVector((-992))
openMapRealVector9 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 19153
# --- translated method: test19153 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(23.049349020695757)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 23.049349020695757)
openMapRealVector1 = openMapRealVector0.unitVector()
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
double1 = openMapRealVector1.getDistance(doubleArray1)
realVector0 = openMapRealVector0.mapSubtract(23.049349020695757)
openMapRealVector2 = OpenMapRealVector(doubleArray0)
openMapRealVector3 = openMapRealVector1.append(doubleArray1)
int0 = openMapRealVector3.getMinIndex()
double2 = openMapRealVector0.getL1Norm()
boolean0 = openMapRealVector3.isInfinite()
openMapRealVector4 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector1.append(realVector0)
int1 = 2339
openMapRealVector6 = OpenMapRealVector(2339, 2339)
openMapRealVector7 = OpenMapRealVector(JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector0.getL1Distance(doubleArray1)
openMapRealVector8 = openMapRealVector5.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 19150
# --- translated method: test19150 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(23.049349020695757)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 23.049349020695757)
openMapRealVector1 = openMapRealVector0.unitVector()
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
double1 = openMapRealVector1.getDistance(doubleArray1)
realVector0 = openMapRealVector0.mapSubtract(23.049349020695757)
openMapRealVector2 = OpenMapRealVector(doubleArray0)
openMapRealVector3 = openMapRealVector1.append(doubleArray1)
int0 = openMapRealVector3.getMinIndex()
double2 = openMapRealVector0.getL1Norm()
openMapRealVector4 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector1.append(realVector0)
int1 = 2339
openMapRealVector6 = OpenMapRealVector(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector0.getL1Distance(doubleArray1)
openMapRealVector7 = openMapRealVector5.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 19053
# --- translated method: test19053 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(23.049349020695757)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 23.049349020695757)
openMapRealVector1 = openMapRealVector0.unitVector()
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
double1 = openMapRealVector1.getDistance(doubleArray1)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtract(23.049349020695757), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector2.hashCode()
openMapRealVector4 = openMapRealVector1.append(doubleArray1)
int1 = openMapRealVector4.getMinIndex()
double2 = openMapRealVector0.getL1Norm()
openMapRealVector5 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector6 = openMapRealVector1.append(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
int2 = 2339
openMapRealVector7 = OpenMapRealVector(JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector0.getL1Distance(doubleArray1)
openMapRealVector8 = openMapRealVector6.ebeMultiply(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 18891
# --- translated method: test18891 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(23.049349020695757)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 23.049349020695757)
openMapRealVector1 = openMapRealVector0.unitVector()
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
double1 = openMapRealVector1.getDistance(doubleArray1)
realVector0 = openMapRealVector0.mapSubtract(23.049349020695757)
openMapRealVector2 = OpenMapRealVector(doubleArray0)
openMapRealVector3 = openMapRealVector1.append(doubleArray1)
int0 = openMapRealVector3.getMinIndex()
double2 = openMapRealVector0.getL1Norm()
openMapRealVector4 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector1.append(realVector0)
int1 = 2339
openMapRealVector6 = OpenMapRealVector(2339, 2339)
openMapRealVector7 = OpenMapRealVector(JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector0.getL1Distance(doubleArray1)
openMapRealVector8 = openMapRealVector5.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 18279
# --- translated method: test18279 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(22.334276615587896)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 22.334276615587896)
openMapRealVector1 = openMapRealVector0.unitVector()
openMapRealVector2 = openMapRealVector0.mapAdd((-2786.0))
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
double1 = openMapRealVector1.getDistance(doubleArray1)
openMapRealVector3 = JObject(openMapRealVector0.mapSubtract(22.334276615587896), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector4 = OpenMapRealVector(doubleArray0)
arrayRealVector0 = JObject(openMapRealVector3.add(doubleArray1), JClass("org.apache.commons.math.linear.ArrayRealVector"))
openMapRealVector4.set(2964)
openMapRealVector5 = openMapRealVector1.append(doubleArray1)
openMapRealVector6 = openMapRealVector3.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = OpenMapRealVector(openMapRealVector2)
openMapRealVector0.set(1.0E-12)
double2 = openMapRealVector7.getL1Distance(openMapRealVector6)
double3 = openMapRealVector7.getNorm()
openMapRealVector6.set((-1.0))
openMapRealVector8 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector9 = openMapRealVector3.ebeMultiply_original(openMapRealVector2)
openMapRealVector10 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))

# Test 18647
# --- translated method: test18647 ---
openMapRealVector0 = OpenMapRealVector()
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 18059
# --- translated method: test18059 ---
openMapRealVector0 = OpenMapRealVector()
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 10448
# --- translated method: test10448 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(5)
double0 = Double((-5355.844857))
doubleArray0[0] = double0
double1 = Double(0.0)
doubleArray0[1] = double1
double2 = Double(0.0)
doubleArray0[2] = double2
doubleArray1 = JArrayJObject((9), JClass("JDouble"))
doubleArray1[0] = (-1840.75)
doubleArray1[1] = 1747.8518
doubleArray1[2] = JDouble(doubleArray0[1])
doubleArray1[3] = JDouble(doubleArray0[0])
doubleArray1[4] = 0.0
doubleArray1[5] = JDouble(doubleArray0[2])
doubleArray1[6] = 0.0
doubleArray1[7] = JDouble(doubleArray0[0])
doubleArray1[8] = (-5355.844857)
openMapRealVector0 = OpenMapRealVector(doubleArray1, (-5355.844857))
realVector0 = openMapRealVector0.mapMultiplyToSelf(0.0)
openMapRealVector1 = openMapRealVector0.append(realVector0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 9656
# --- translated method: test9656 ---
openMapRealVector0 = OpenMapRealVector()
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 7343
# --- translated method: test7343 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double((-993.9097))
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2924.848562516657)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
doubleArray1 = openMapRealVector1.toArray()
double1 = openMapRealVector0.getDistance(openMapRealVector1)
int0 = openMapRealVector1.hashCode()
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 92
# --- translated method: test92 ---
openMapRealVector0 = OpenMapRealVector()
int0 = 0
openMapRealVector1 = OpenMapRealVector(openMapRealVector0, 0)
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13831
# --- translated method: test13831 ---
openMapRealVector0 = OpenMapRealVector(1)
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = JDouble(1)
doubleArray0[1] = 1.0E-12
abs0 = Abs()
openMapRealVector1 = JObject(openMapRealVector0.mapToSelf(abs0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13371
# --- translated method: test13371 ---
int0 = 1
openMapRealVector0 = OpenMapRealVector(1)
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = JDouble(1)
doubleArray0[1] = 1.0E-12
abs0 = Abs()
openMapRealVector1 = JObject(openMapRealVector0.mapToSelf(abs0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13162
# --- translated method: test13162 ---
openMapRealVector0 = OpenMapRealVector(536, 536)
realVector0 = openMapRealVector0.mapSubtractToSelf(536)
openMapRealVector1 = openMapRealVector0.ebeMultiply(realVector0)

# Test 18272
# --- translated method: test18272 ---
openMapRealVector0 = OpenMapRealVector(15, 15, 1156.89254067)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(15)
openMapRealVector2 = openMapRealVector1.append(1156.89254067)
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 13730
# --- translated method: test13730 ---
openMapRealVector0 = OpenMapRealVector(15, 15, 15)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(15)
openMapRealVector2 = openMapRealVector1.append(JDouble(15))
arrayRealVector0 = ArrayRealVector(15)
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 10680
# --- translated method: test10680 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 1.0
doubleArray0[1] = 1387.23667
double0 = (-1669.377)
doubleArray0[2] = (-1669.377)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector0.hashCode()
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector0.add(openMapRealVector2)
openMapRealVector4 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 8616
# --- translated method: test8616 ---
double0 = 1156.89254067
openMapRealVector0 = OpenMapRealVector(15, 15, 1156.89254067)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(15)
openMapRealVector2 = openMapRealVector1.append(1156.89254067)
arrayRealVector0 = ArrayRealVector(15)
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3171
# --- translated method: test3171 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 1.0
doubleArray0[1] = 1387.23667
doubleArray0[2] = 12.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector0.hashCode()
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector0.add(openMapRealVector2)
openMapRealVector4 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 532
# --- translated method: test532 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 1.0
doubleArray0[1] = 1387.23667
doubleArray0[2] = 12.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector0.hashCode()
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector0.add(openMapRealVector2)
openMapRealVector4 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 68
# --- translated method: test68 ---
int0 = 811
openMapRealVector0 = OpenMapRealVector(811, 811)
openMapRealVector1 = OpenMapRealVector(811)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 6654
# --- translated method: test6654 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 4.503599627370522E15
doubleArray0[1] = 4.503599627370522E15
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(1195, 1195, 4.503599627370522E15)
openMapRealVector2 = openMapRealVector1.mapAdd(1195)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 5737
# --- translated method: test5737 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = 783.24016579
openMapRealVector0 = OpenMapRealVector(doubleArray0, 783.24016579)
openMapRealVector1 = openMapRealVector0.ebeDivide(doubleArray0)
double0 = openMapRealVector1.getNorm()
openMapRealVector_OpenMapEntry0 = openMapRealVector1.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
openMapRealVector2 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 5056
# --- translated method: test5056 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 4.503599627370496E15
doubleArray0[1] = 4.503599627370496E15
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(1223, 1223, 4.503599627370496E15)
openMapRealVector2 = openMapRealVector1.mapAdd(1223)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 6833
# --- translated method: test6833 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = 783.24016579
openMapRealVector0 = OpenMapRealVector(doubleArray0, 783.24016579)
openMapRealVector1 = openMapRealVector0.ebeDivide(doubleArray0)
double0 = openMapRealVector1.getNorm()
openMapRealVector2 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 6111
# --- translated method: test6111 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = 783.24016579
openMapRealVector0 = OpenMapRealVector(doubleArray0, 783.24016579)
openMapRealVector1 = openMapRealVector0.ebeDivide(doubleArray0)
openMapRealVector2 = openMapRealVector1.mapAddToSelf(1.0E-12)
openMapRealVector3 = JObject(openMapRealVector2.projection((RealVector) openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double0 = openMapRealVector2.getSparsity()
doubleArray1 = JArray(JClass("java.lang.Double"))(1)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
arrayRealVector0 = ArrayRealVector(doubleArray1)
openMapRealVector4 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
boolean0 = openMapRealVector4.isInfinite()
openMapRealVector5 = OpenMapRealVector(doubleArray1)
openMapRealVector6 = openMapRealVector3.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2288
# --- translated method: test2288 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 1657.021854096366
doubleArray0[1] = 575.51778188679
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(doubleArray0, 1657.021854096366)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector_OpenMapEntry0 = openMapRealVector2.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
openMapRealVector3 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))

# Test 2042
# --- translated method: test2042 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 402.42189588622733
doubleArray0[1] = 402.42189588622733
doubleArray0[2] = (-765.40214)
doubleArray0[3] = 1.1430250008909141E-8
doubleArray0[4] = (-2748.78274980166)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 402.42189588622733)
openMapRealVector_OpenMapEntry0 = openMapRealVector0.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 94
# --- translated method: test94 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 402.42189588622733
doubleArray0[1] = 0.0
doubleArray0[2] = (-765.40214)
doubleArray0[3] = 1.1430250008909141E-8
doubleArray0[4] = (-2748.78274980166)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 0.0)
openMapRealVector_OpenMapEntry0 = openMapRealVector0.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 15260
# --- translated method: test15260 ---
doubleArray0 = JArrayJObject((13), JClass("JDouble"))
doubleArray0[1] = 0.0
doubleArray0[2] = 1382.0962169847512
doubleArray0[10] = (-2864.340618347)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 19238
# --- translated method: test19238 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2864.340618347)
doubleArray0[2] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))

# Test 6775
# --- translated method: test6775 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 64.18847173
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector2.getL1Distance(doubleArray0)
openMapRealVector3 = openMapRealVector1.ebeMultiply(doubleArray0)

# Test 4929
# --- translated method: test4929 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 64.18847173
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = openMapRealVector2.ebeMultiply(doubleArray0)
openMapRealVector3.unitize()
arrayRealVector0 = ArrayRealVector(openMapRealVector1)
openMapRealVector4 = OpenMapRealVector(doubleArray0, 64.18847173)
openMapRealVector5 = openMapRealVector4.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector1.getL1Distance(doubleArray0)
openMapRealVector6 = openMapRealVector5.ebeMultiply(doubleArray0)

# Test 4395
# --- translated method: test4395 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 64.18847173
doubleArray0[1] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))

# Test 3441
# --- translated method: test3441 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 64.18847173
doubleArray0[1] = 0.0
doubleArray0[2] = 1382.0962169847512
doubleArray0[3] = (-2864.340618347)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector2.getL1Distance(doubleArray0)
openMapRealVector3 = openMapRealVector1.ebeMultiply(doubleArray0)
openMapRealVector3.unitize()
arrayRealVector0 = ArrayRealVector(openMapRealVector2)
openMapRealVector4 = openMapRealVector1.subtract(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector4.getL1Distance(doubleArray0)
openMapRealVector5 = openMapRealVector1.ebeMultiply(doubleArray0)

# Test 2652
# --- translated method: test2652 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 64.18847173
doubleArray0[2] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector2.getL1Distance(doubleArray0)
openMapRealVector3 = openMapRealVector1.ebeMultiply(doubleArray0)

# Test 2554
# --- translated method: test2554 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 64.18847173
doubleArray0[1] = 0.0
doubleArray0[2] = 1382.0962169847512
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
