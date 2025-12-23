# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_98\PassingTests.java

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

# Test 3949
# --- translated method: test3949 ---
realMatrixImpl0 = RealMatrixImpl(588, 588)
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(588)
doubleArray0[1] = JDouble(588)
doubleArray0[2] = JDouble(588)
doubleArray0[3] = (-2113.8783128014416)
doubleArray0[4] = JDouble(588)
doubleArray0[5] = JDouble(588)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[1]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = JArrayJObject((6), JClass("JDouble"))
doubleArray2[0] = (-1278.7804345412742)
doubleArray2[1] = (-1278.7804345412742)
doubleArray2[2] = JDouble(588)
doubleArray2[3] = (-2113.8783128014416)
doubleArray2[1] = (-2113.8783128014416)
int0 = realMatrixImpl1.hashCode()
doubleArray2[5] = 1619.25399088892
doubleArray3 = realMatrixImpl1.operate(doubleArray2)

# Test 3377
# --- translated method: test3377 ---
realMatrixImpl0 = RealMatrixImpl(588, 588)
doubleArray0 = JArrayJObject((19), JClass("JDouble"))
doubleArray0[0] = JDouble(588)
doubleArray0[1] = JDouble(588)
doubleArray0[4] = JDouble(588)
doubleArray0[5] = JDouble(588)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[1]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
int0 = realMatrixImpl1.hashCode()
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 2550
# --- translated method: test2550 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 1335
# --- translated method: test1335 ---
int0 = 588
realMatrixImpl0 = RealMatrixImpl(588, 588)
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(588)
doubleArray0[1] = JDouble(588)
doubleArray0[2] = JDouble(588)
doubleArray0[3] = (-2113.8783128014416)
doubleArray0[4] = (-1278.7804345412742)
doubleArray0[5] = JDouble(588)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[1]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 2873
# --- translated method: test2873 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2001.0231177319572)
doubleArray0[3] = (-316.2138687538371)
doubleArray0[4] = (-5407.441208523695)
doubleArray0[5] = (-5407.441208523695)
doubleArray0[6] = (-2038.79)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.getRowMatrix(0)
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 0
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
intArray0[6] = 0
realMatrix1 = realMatrix0.getSubMatrix(intArray0, intArray0)
realMatrix2 = realMatrixImpl0.multiply(realMatrix0)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl0.data = doubleArray1
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 1875
# --- translated method: test1875 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
double0 = 330.9
double1 = 1403.2
double2 = 1137.86319843
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl1.operate(doubleArray0)

# Test 6984
# --- translated method: test6984 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[5]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
realMatrix0 = realMatrixImpl0.copy()
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 833
# --- translated method: test833 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))[5]
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.operate(doubleArray0[1])

# Test 108128
# --- translated method: test108128 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 2856
# --- translated method: test2856 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 1.0E-11
doubleArray0[1] = (-3618.6460985758)
doubleArray0[2] = (-3618.6460985758)
doubleArray0[3] = 4.9E-324
doubleArray0[4] = 0.0
doubleArray1 = JArrayJObject((5), JClass("JDouble"))[8]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 2072
# --- translated method: test2072 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[7]
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 2993
# --- translated method: test2993 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 1540
# --- translated method: test1540 ---
doubleArray0 = JArrayJObject((13), JClass("JDouble"))
doubleArray1 = JArrayJObject((3), JClass("JDouble"))[2]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
realMatrix0 = realMatrixImpl0.scalarAdd(10.0)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 1187
# --- translated method: test1187 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = (-1272.3678274040312)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[4]
int0 = 7
double0 = realMatrixImpl0.getTrace()
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 2352
# --- translated method: test2352 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 2439
# --- translated method: test2439 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 1120.0415835170859
doubleArray0[1] = 1120.0415835170859
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 1790
# --- translated method: test1790 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = 4768.0
doubleArray1[1] = 4768.0
doubleArray1[2] = (-1393.36485265588)
doubleArray1[3] = 2.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray2 = JArrayJObject((1), JClass("JDouble"))
doubleArray2[0] = 2.0
doubleArray3 = realMatrixImpl0.operate(doubleArray2)

# Test 839
# --- translated method: test839 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.transpose()
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray2 = JArrayJObject((6), JClass("JDouble"))[9]
realMatrixImpl1 = RealMatrixImpl(doubleArray2)
realMatrix1 = realMatrixImpl1.scalarMultiply((-1.0))
doubleArray3 = realMatrixImpl1.operate(doubleArray0)

# Test 107
# --- translated method: test107 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 1.0E-11
doubleArray0[1] = 0.0
doubleArray0[2] = (-1.0)
doubleArray0[3] = 1.0
doubleArray0[4] = 0.0
doubleArray0[5] = 3804.2090465
doubleArray0[6] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.transpose()
doubleArray1 = JArrayJObject((5), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
doubleArray2 = JArrayJObject((9), JClass("JDouble"))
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
realMatrixImpl0.data = doubleArray1
realMatrix1 = realMatrix0.scalarMultiply(3804.2090465)
doubleArray3 = realMatrix0.operate(doubleArray0)

# Test 1170
# --- translated method: test1170 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = 7.911360232578943
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl1.operate(doubleArray0)

# Test 4581
# --- translated method: test4581 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = 1.0E-11
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[1]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl3 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl3.operate(doubleArray0)

# Test 2264
# --- translated method: test2264 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 0.0
realMatrixImpl0 = RealMatrixImpl(4, 4)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 1828
# --- translated method: test1828 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))[7]
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = 0.0
doubleArray1[1] = 702.37623
doubleArray1[2] = 1.0
doubleArray1[3] = 0.0
doubleArray0[0] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray2 = realMatrixImpl0.operate(doubleArray1)

# Test 1317
# --- translated method: test1317 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray1 = JArrayJObject((7), JClass("JDouble"))[7]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 99
# --- translated method: test99 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))[7]
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = 0.0
doubleArray1[1] = 702.37623
doubleArray1[2] = 1.0
doubleArray1[3] = 0.0
doubleArray0[0] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray2 = realMatrixImpl0.operate(doubleArray1)

# Test 1460
# --- translated method: test1460 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 641.0200980203169
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[0]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 65
# --- translated method: test65 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 3147.1542159
doubleArray0[1] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[7]
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1, False)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 726
# --- translated method: test726 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = JDouble((-2702))
doubleArray0[1] = JDouble((-2702))
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 1951
# --- translated method: test1951 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-1297.302932135194)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
boolean0 = realMatrixImpl0.isSingular()
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 3681
# --- translated method: test3681 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))[5]
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
doubleArray1[0] = (-499.5)
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrixImpl1 = RealMatrixImpl(doubleArray0, True)
int0 = realMatrixImpl1.getRowDimension()
doubleArray2 = realMatrixImpl0.operate(doubleArray1)

# Test 2416
# --- translated method: test2416 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))[3]
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.operate(doubleArray0[0])

# Test 1043
# --- translated method: test1043 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))[6]
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = 0.0
doubleArray1[1] = 0.0
doubleArray1[2] = (-140.02738621067)
doubleArray1[3] = 0.0
doubleArray0[0] = doubleArray1
doubleArray2 = JArrayJObject((5), JClass("JDouble"))
doubleArray2[0] = 0.0
doubleArray2[1] = (-140.02738621067)
doubleArray2[2] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl0.transpose()
int0 = 4
realMatrixImpl1 = RealMatrixImpl(4, 4)
doubleArray3 = realMatrixImpl1.operate(doubleArray1)

# Test 2189
# --- translated method: test2189 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 3148.741
doubleArray0[1] = 3148.741
doubleArray0[2] = (-609.0860816881882)
doubleArray0[3] = 1.0
doubleArray0[4] = (-1.0)
doubleArray1 = JArrayJObject((3), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
doubleArray3 = realMatrixImpl0.operate(doubleArray0)

# Test 4473
# --- translated method: test4473 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 1.0E-11
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = (-1.0)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 3297
# --- translated method: test3297 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 1.0E-11
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[8]
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 2806
# --- translated method: test2806 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 1.0E-11
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = (-1.0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[3]
doubleArray2 = JArrayJObject((1), JClass("JDouble"))
doubleArray2[0] = 0.0
doubleArray1[0] = doubleArray2
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray3 = realMatrixImpl0.operate(doubleArray2)

# Test 2262
# --- translated method: test2262 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
double0 = 0.0
doubleArray0[0] = 0.0
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 2165
# --- translated method: test2165 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-1.0)
doubleArray0[1] = 1.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[2]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 1852
# --- translated method: test1852 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-1.0)
doubleArray0[1] = 1.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 117719
# --- translated method: test117719 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))[2]
realMatrixImpl0 = RealMatrixImpl(doubleArray0, True)
realMatrixImpl1 = RealMatrixImpl(doubleArray0, True)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))
doubleArray1[0] = 0.0
doubleArray1[0] = 0.0
doubleArray2 = realMatrixImpl1.operate_original(doubleArray1)
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
doubleArray3 = realMatrixImpl2.operate(doubleArray1)

# Test 1072
# --- translated method: test1072 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))[2]
realMatrixImpl0 = RealMatrixImpl(doubleArray0, True)
realMatrixImpl1 = RealMatrixImpl(doubleArray0, True)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))
doubleArray1[0] = 0.0
doubleArray1[1] = 0.0
doubleArray2 = realMatrixImpl1.operate_original(doubleArray1)
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
doubleArray3 = realMatrixImpl2.operate(doubleArray1)

# Test 635
# --- translated method: test635 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-5199.31579)
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[7]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
realMatrixImpl0.parity = 7
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 4157
# --- translated method: test4157 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArrayJObject((4), JClass("JDouble"))[1]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
doubleArray3 = JArrayJObject((6), JClass("JDouble"))
doubleArray4 = JArrayJObject((9), JClass("JDouble"))[4]
doubleArray4[0] = doubleArray2
doubleArray4[1] = doubleArray2
doubleArray4[2] = doubleArray0
doubleArray4[3] = doubleArray2
doubleArray4[5] = doubleArray3
doubleArray5 = realMatrixImpl0.operate(doubleArray2)

# Test 1791
# --- translated method: test1791 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArrayJObject((4), JClass("JDouble"))[1]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 6359
# --- translated method: test6359 ---
doubleArray0 = JArrayJObject((13), JClass("JDouble"))
doubleArray0[7] = (-1191.21785)
realMatrixImpl0 = RealMatrixImpl()
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[0]
doubleArray1[0] = doubleArray0
realMatrixImpl0.data = doubleArray1
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 4484
# --- translated method: test4484 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((4), JClass("JDouble"))[2]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 1926
# --- translated method: test1926 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply(Double.POSITIVE_INFINITY)
double0 = realMatrixImpl0.getTrace()
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 1847
# --- translated method: test1847 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
realMatrix0 = realMatrixImpl0.scalarMultiply(2290.915177)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 1156
# --- translated method: test1156 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[1] = 0.0
doubleArray1 = JArrayJObject((3), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
realMatrix0 = realMatrixImpl0.transpose()
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 1801
# --- translated method: test1801 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
doubleArray1 = JArrayJObject((4), JClass("JDouble"))[0]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 1641
# --- translated method: test1641 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[0]
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
doubleArray2[0] = (-3409.989792811)
doubleArray2[1] = (-2466.92)
doubleArray2[2] = 3254.8
doubleArray2[3] = 2519203.8400000003
doubleArray2[4] = 1.0
doubleArray2[5] = 569.0
doubleArray2[6] = (-917.4521992854)
doubleArray1[0] = doubleArray2
realMatrixImpl1 = RealMatrixImpl(doubleArray1, True)
doubleArray3 = realMatrixImpl1.operate(doubleArray2)

# Test 2934
# --- translated method: test2934 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = 0.0
realMatrix0 = realMatrixImpl0.scalarMultiply((-1587.2))
realMatrix1 = realMatrix0.transpose()
realMatrix2 = realMatrix1.scalarMultiply(0.0)
doubleArray1[2] = (-513.82113683636)
doubleArray2 = realMatrix1.operate(doubleArray0)

# Test 2146
# --- translated method: test2146 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))[7]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
string0 = realMatrixImpl0.toString()
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 8489
# --- translated method: test8489 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0.data = doubleArray1
doubleArray2 = JArrayJObject((6), JClass("JDouble"))
doubleArray2[0] = 0.0
doubleArray3 = realMatrixImpl0.operate(doubleArray0)

# Test 7595
# --- translated method: test7595 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0.data = doubleArray1
realMatrix0 = realMatrixImpl0.scalarMultiply((-1.0))
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
doubleArray3 = realMatrix0.operate(doubleArray2)

# Test 1395
# --- translated method: test1395 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = (-2689.94902)
doubleArray0[1] = 1718.8590775
doubleArray0[2] = 0.0
doubleArray1 = JArrayJObject((4), JClass("JDouble"))[1]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
boolean0 = realMatrixImpl0.isSingular()
doubleArray3 = realMatrixImpl0.operate(doubleArray0)

# Test 7257
# --- translated method: test7257 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((8), JClass("JDouble"))[0]
doubleArray2 = JArrayJObject((6), JClass("JDouble"))
doubleArray2[0] = 0.0
realMatrix0 = realMatrixImpl0.scalarMultiply((-1587.2))
doubleArray2[2] = (-513.82113683636)
doubleArray2[3] = (-513.82113683636)
doubleArray1[0] = doubleArray2
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray3 = JArrayJObject((8), JClass("JDouble"))
doubleArray3[0] = (-513.82113683636)
realMatrixImpl1 = JObject(realMatrixImpl0.transpose(), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
doubleArray3[1] = (-1587.2)
doubleArray3[2] = (-513.82113683636)
doubleArray0[3] = (-513.82113683636)
doubleArray3[4] = (-1587.2)
doubleArray4 = realMatrixImpl1.operate(doubleArray2)

# Test 7199
# --- translated method: test7199 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[0]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
realMatrixImpl1 = JObject(realMatrixImpl0.scalarMultiply(0.0), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
boolean0 = realMatrixImpl1.isSingular()
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 7066
# --- translated method: test7066 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArrayJObject((4), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, False)
realMatrix0 = realMatrixImpl0.scalarMultiply((-513.82113683636))
realMatrix1 = realMatrixImpl0.scalarAdd((-513.82113683636))
realMatrix2 = realMatrixImpl0.scalarMultiply(0.0)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 599
# --- translated method: test599 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl0.scalarMultiply((-533.77946))
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 6179
# --- translated method: test6179 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[5] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[5]
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 6029
# --- translated method: test6029 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[5]
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 7432
# --- translated method: test7432 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[2] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[5]
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)
realMatrix0 = realMatrixImpl1.scalarMultiply(815536.9083866706)
doubleArray3 = realMatrixImpl1.operate(doubleArray2)

# Test 4022
# --- translated method: test4022 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[5]
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)
realMatrix0 = realMatrixImpl1.scalarMultiply(815536.9083866706)
doubleArray3 = realMatrixImpl1.operate(doubleArray2)

# Test 1108
# --- translated method: test1108 ---
doubleArray0 = JArrayJObject((10), JClass("JDouble"))
doubleArray0[0] = (-1191.21785)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[5]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
string0 = realMatrixImpl0.toString()
doubleArray2 = realMatrixImpl0.operate_original(doubleArray0)
doubleArray3 = realMatrixImpl0.operate(doubleArray0)

# Test 6884
# --- translated method: test6884 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[0]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 7930
# --- translated method: test7930 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[0]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 9736
# --- translated method: test9736 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = (-513.82113683636)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
int0 = realMatrixImpl0.hashCode()
doubleArray1 = JArrayJObject((5), JClass("JDouble"))[6]
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 9656
# --- translated method: test9656 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = (-513.82113683636)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
int0 = realMatrixImpl0.hashCode()
doubleArray1 = JArrayJObject((5), JClass("JDouble"))[6]
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 931
# --- translated method: test931_dup1 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArrayJObject((4), JClass("JDouble"))[5]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 5688
# --- translated method: test5688 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))[8]
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[0] = (-435.903005286)
doubleArray1[1] = 2.0
doubleArray1[2] = 2519203.8400000003
doubleArray1[3] = (-3243.20059932)
doubleArray1[4] = Double.NEGATIVE_INFINITY
doubleArray1[5] = 1.0E-11
doubleArray1[6] = 136.7627683299
doubleArray0[0] = doubleArray1
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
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
doubleArray3 = realMatrixImpl0.operate(doubleArray1)

# Test 1203
# --- translated method: test1203 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray1 = JArrayJObject((3), JClass("JDouble"))[8]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
int0 = realMatrixImpl0.hashCode()
int1 = realMatrixImpl0.hashCode()
realMatrix0 = realMatrixImpl0.scalarMultiply(1.0E-11)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 39
# --- translated method: test39 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = (-2002.3)
doubleArray1 = JArrayJObject((2), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
realMatrixImpl0.setSubMatrix(doubleArray1, 0, 0)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 5579
# --- translated method: test5579 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrixImpl1 = RealMatrixImpl()
doubleArray1 = JArrayJObject((7), JClass("JDouble"))[3]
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
doubleArray2 = realMatrixImpl3.operate(doubleArray0)

# Test 5537
# --- translated method: test5537 ---
doubleArray0 = JArrayJObject((10), JClass("JDouble"))
doubleArray0[0] = (-1191.21785)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((7), JClass("JDouble"))[9]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
doubleArray1[6] = doubleArray0
realMatrixImpl2 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl2.scalarMultiply((-1191.21785))
doubleArray2 = realMatrix0.operate(doubleArray0)

# Test 6794
# --- translated method: test6794 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[1]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl0.preMultiply(doubleArray0)
doubleArray3 = realMatrixImpl0.operate(doubleArray0)

# Test 59
# --- translated method: test59 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
double0 = 0.0
doubleArray0[0] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
double1 = realMatrixImpl0.getTrace()
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 6840
# --- translated method: test6840 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray1 = JArrayJObject((3), JClass("JDouble"))[4]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1, True)
boolean0 = realMatrixImpl0.isSingular()
realMatrix0 = realMatrixImpl0.scalarMultiply((-513.82113683636))
doubleArray2 = realMatrixImpl0.operate(doubleArray0)
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[0] = 4996
intArray0[1] = 4987
intArray0[2] = 4987
intArray0[3] = 3687
intArray0[6] = 4991
doubleArray3 = realMatrix0.operate(doubleArray0)

# Test 85
# --- translated method: test85 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply(1307.9)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 6815
# --- translated method: test6815 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))[3]
realMatrixImpl0 = RealMatrixImpl(doubleArray0, True)
doubleArray1 = realMatrixImpl0.operate(doubleArray0[1])

# Test 803
# --- translated method: test803 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[1] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1587.2)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[8]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray2 = JArrayJObject((6), JClass("JDouble"))
doubleArray2[0] = 10.0
doubleArray2[1] = 1.0E-11
doubleArray2[2] = 0.5
doubleArray2[3] = (-3192.5340104922)
doubleArray2[4] = 896.957244654
doubleArray2[5] = (-4.9E-324)
doubleArray1[5] = doubleArray2
realMatrixImpl0.data = doubleArray1
realMatrix0 = realMatrixImpl0.scalarMultiply((-1587.2))
doubleArray3 = realMatrixImpl0.operate(doubleArray0)

# Test 3022
# --- translated method: test3022 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = (-1.0)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrixImpl1 = JObject(realMatrixImpl0.copy(), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
realMatrixImpl3 = JObject(realMatrixImpl2.copy(), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
realMatrixImpl4 = JObject(realMatrixImpl1.preMultiply((RealMatrix) realMatrixImpl0), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
doubleArray1 = realMatrixImpl1.operate(doubleArray0)
realMatrixImpl1.luDecompose()
doubleArray2 = realMatrixImpl1.preMultiply(doubleArray0)
int0 = realMatrixImpl2.hashCode()
realMatrixImpl5 = RealMatrixImpl(doubleArray1)
realMatrixImpl6 = JObject(realMatrixImpl5.scalarMultiply((-1.0)), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
doubleArray3 = realMatrixImpl1.operate(doubleArray0)

# Test 1655
# --- translated method: test1655 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply(0.0)
realMatrixImpl1 = realMatrixImpl0.add(realMatrixImpl0)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 1090
# --- translated method: test1090 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-513.82113683636)
doubleArray0[2] = 0.0
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[2]
doubleArray1[0] = doubleArray0
realMatrixImpl0 = RealMatrixImpl(doubleArray1)
realMatrix0 = realMatrixImpl0.scalarMultiply((-513.82113683636))
realMatrixImpl1 = RealMatrixImpl(doubleArray1, True)
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 278
# --- translated method: test278 ---
realMatrixImpl0 = RealMatrixImpl()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[5]
doubleArray1[0] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 81
# --- translated method: test81 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = (-1.0)
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.copy()
realMatrix1 = realMatrixImpl0.preMultiply(realMatrix0)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 5713
# --- translated method: test5713 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))[5]
doubleArray1 = JArrayJObject((2), JClass("JDouble"))
doubleArray1[0] = 0.0
doubleArray1[1] = (-230.85075935497593)
doubleArray0[0] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply((-3196.68462641))
realMatrix1 = realMatrixImpl0.add(JObject(realMatrixImpl0, JClass("org.apache.commons.math.linear.RealMatrix")))
doubleArray2 = realMatrixImpl0.operate_original(doubleArray1)
int0 = realMatrixImpl0.getColumnDimension()
doubleArray3 = realMatrix1.operate(doubleArray1)

# Test 4633
# --- translated method: test4633 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarAdd(0.0)
realMatrix1 = realMatrixImpl0.scalarMultiply(2519203.8400000003)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)

# Test 1746
# --- translated method: test1746 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))[5]
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply((-3196.68462641))
realMatrix1 = realMatrixImpl0.subtract(realMatrix0)
realMatrixImpl1 = JObject(realMatrixImpl0.add(realMatrix1), JClass("org.apache.commons.math.linear.RealMatrixImpl"))
realMatrixImpl2 = realMatrixImpl1.add(realMatrixImpl0)
int0 = realMatrixImpl0.getColumnDimension()
doubleArray1 = realMatrixImpl1.operate(doubleArray0[0])

# Test 1226
# --- translated method: test1226 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
doubleArray0[0] = 460.16765723784806
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)
realMatrixImpl0.parity = (-1)
realMatrix0 = realMatrixImpl0.getLUMatrix()
doubleArray2 = realMatrixImpl0.operate(doubleArray1)

# Test 15171
# --- translated method: test15171 ---
realMatrixImpl0 = RealMatrixImpl(303, 303)
doubleArray0 = JArrayJObject((1), JClass("JDouble"))[3]
realMatrixImpl0.data = doubleArray0
realMatrixImpl1 = RealMatrixImpl(303, 303)
double0 = realMatrixImpl1.getTrace()
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((3), JClass("JDouble"))
doubleArray1[1] = JDouble(303)
doubleArray1[2] = (-200.7668)
doubleArray2 = realMatrixImpl2.operate(doubleArray1)
realMatrixImpl3 = RealMatrixImpl(doubleArray0)
doubleArray3 = realMatrixImpl3.operate(doubleArray2)
object0 = Object()
doubleArray4 = realMatrixImpl0.operate(doubleArray0[0])

# Test 6827
# --- translated method: test6827 ---
realMatrixImpl0 = RealMatrixImpl(303, 303)
doubleArray0 = JArrayJObject((16), JClass("JDouble"))
doubleArray0[0] = JDouble(303)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
realMatrixImpl0.data = doubleArray1
doubleArray2 = realMatrixImpl0.operate(doubleArray0)

# Test 4549
# --- translated method: test4549 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray1 = JArrayJObject((6), JClass("JDouble"))[6]
doubleArray1[0] = doubleArray0
doubleArray1[1] = doubleArray0
doubleArray1[2] = doubleArray0
doubleArray1[3] = doubleArray0
doubleArray1[4] = doubleArray0
doubleArray1[5] = doubleArray0
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = realMatrixImpl1.operate(doubleArray0)

# Test 3535
# --- translated method: test3535 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.copy()
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
realMatrixImpl2 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrix0.operate(doubleArray0)
doubleArray2 = realMatrixImpl2.operate(doubleArray0)

# Test 3237
# --- translated method: test3237 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.copy()
doubleArray1 = realMatrixImpl0.operate_original(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray1)
doubleArray2 = JArrayJObject((1), JClass("JDouble"))[2]
realMatrixImpl2 = RealMatrixImpl(doubleArray1)
doubleArray3 = realMatrix0.operate(doubleArray1)
doubleArray4 = realMatrixImpl2.operate(doubleArray1)

# Test 5873
# --- translated method: test5873 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))[5]
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[1] = 0.0
doubleArray1[3] = 0.0
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrixImpl1 = RealMatrixImpl(doubleArray0, True)
doubleArray2 = JArrayJObject((7), JClass("JDouble"))[8]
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
doubleArray3 = realMatrixImpl3.operate(doubleArray1)

# Test 1784
# --- translated method: test1784 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))[5]
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[2] = 0.0
doubleArray1[3] = 0.3654170068914022
doubleArray1[4] = (-3036.449688)
doubleArray1[5] = 78.3
doubleArray1[6] = 0.0
doubleArray0[0] = doubleArray1
doubleArray0[1] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
boolean0 = realMatrixImpl0.isSquare()
doubleArray2 = realMatrixImpl0.operate(doubleArray1)

# Test 296
# --- translated method: test296 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))[5]
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[1] = 0.0
doubleArray1[2] = 0.0
doubleArray1[3] = 1.0
doubleArray1[4] = (-3036.449688)
doubleArray1[5] = 78.33831911127
doubleArray1[6] = 0.0
doubleArray0[0] = doubleArray1
doubleArray0[1] = doubleArray1
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
doubleArray2 = realMatrixImpl0.operate_original(doubleArray1)
boolean0 = realMatrixImpl0.isSquare()
doubleArray3 = realMatrixImpl0.operate(doubleArray2)

# Test 5998
# --- translated method: test5998 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray1 = JArrayJObject((7), JClass("JDouble"))[3]
doubleArray1[0] = doubleArray0
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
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
doubleArray4 = realMatrixImpl0.operate(doubleArray0)

# Test 3799
# --- translated method: test3799 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
realMatrixImpl0 = RealMatrixImpl(doubleArray0)
realMatrix0 = realMatrixImpl0.scalarMultiply(1.0E-11)
realMatrixImpl1 = RealMatrixImpl(doubleArray0)
doubleArray1 = realMatrixImpl0.operate(doubleArray0)
