# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_56\PassingTests.java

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

# Test 12218
# --- translated method: test12218 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-1)
int0 = 14
intArray1 = JArrayJObject((2), JClass("JInt"))
intArray1[0] = 14
intArray1[1] = 14
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
int1 = 0
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter1.getSizes()
int2 = 30
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray3 = multidimensionalCounter1.getCounts(30)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.Iterator()
multidimensionalCounter2 = MultidimensionalCounter(intArray2)
intArray4 = multidimensionalCounter1.getCounts(0)
intArray5 = multidimensionalCounter0.getCounts(30)

# Test 10198
# --- translated method: test10198 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-1)
intArray1 = JArrayJObject((2), JClass("JInt"))
intArray1[0] = 14
intArray1[1] = 14
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter1.getSizes()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray3 = multidimensionalCounter1.getCounts(30)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.Iterator()
multidimensionalCounter2 = MultidimensionalCounter(intArray2)
intArray4 = multidimensionalCounter1.getCounts(0)
intArray5 = multidimensionalCounter0.getCounts(30)

# Test 1731
# --- translated method: test1731 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = 242
intArray0[1] = 4342
intArray0[2] = 14
intArray0[3] = 2119
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(2119)

# Test 14059
# --- translated method: test14059 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1177
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getSize()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.Iterator()
intArray1 = multidimensionalCounter_Iterator0.getCounts()

# Test 1080
# --- translated method: test1080 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 4202
intArray0[1] = 1266
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getSize()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
intArray1 = multidimensionalCounter_Iterator0.getCounts()

# Test 510
# --- translated method: test510 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter1.Iterator()
multidimensionalCounter2 = MultidimensionalCounter(intArray0)
intArray2 = multidimensionalCounter2.getCounts(1)

# Test 825
# --- translated method: test825 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1651)
intArray0[1] = 805
intArray0[2] = 1085
intArray0[3] = 2
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(2)

# Test 2737
# --- translated method: test2737 ---
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = (-484)
intArray0[1] = (-484)
intArray0[3] = 16
intArray1 = JArrayJObject((1), JClass("JInt"))
intArray1[0] = 16
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter0.getCounts(1)

# Test 1728
# --- translated method: test1728 ---
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = (-484)
intArray0[1] = (-484)
intArray0[3] = 16
intArray1 = JArrayJObject((1), JClass("JInt"))
intArray1[0] = 16
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter0.getCounts(1)

# Test 2111
# --- translated method: test2111 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = 134
intArray0[1] = (-1761)
intArray0[2] = 1668
intArray0[3] = 1211
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1211)

# Test 2169
# --- translated method: test2169 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 9996
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
string0 = multidimensionalCounter0.toString()
intArray1 = multidimensionalCounter0.getCounts(1)

# Test 11851
# --- translated method: test11851 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(2)

# Test 5921
# --- translated method: test5921 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getSizes()
intArray2 = multidimensionalCounter0.getCounts(0)
intArray3 = multidimensionalCounter0.getCounts(0)

# Test 882
# --- translated method: test882 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 10018
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getDimension()
intArray1 = multidimensionalCounter0.getSizes()
intArray2 = multidimensionalCounter0.getSizes()
intArray3 = multidimensionalCounter0.getCounts(1)

# Test 10621
# --- translated method: test10621 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = 2034
intArray0[1] = 137
intArray0[2] = 15
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(137)

# Test 10634
# --- translated method: test10634 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = 2034
int0 = 137
intArray0[1] = 137
int1 = 15
intArray0[2] = 15
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(137)

# Test 10458
# --- translated method: test10458 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = 2034
intArray0[1] = 137
int0 = 15
intArray0[2] = 15
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(137)

# Test 5768
# --- translated method: test5768 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
int0 = 2390
intArray0[0] = 2390
intArray0[1] = 1139
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1139)
int1 = multidimensionalCounter0.getCount(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter_Iterator0.getCounts()
spliterator0 = multidimensionalCounter0.spliterator()
integer0 = multidimensionalCounter_Iterator0.next()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
int2 = multidimensionalCounter0.getDimension()
intArray3 = multidimensionalCounter_Iterator0.getCounts()

# Test 3826
# --- translated method: test3826 ---
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[0] = 1470
intArray0[1] = 316257
intArray0[2] = (-769)
intArray0[3] = 2189110
intArray0[4] = 237
intArray0[5] = (-900)
intArray0[6] = (-115)
intArray0[7] = 1
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getSize()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter2 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter2.getSizes()
intArray2 = multidimensionalCounter_Iterator0.getCounts()

# Test 4756
# --- translated method: test4756 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 2390
int0 = 1139
intArray0[1] = 1139
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1139)

# Test 4755
# --- translated method: test4755 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 2390
intArray0[1] = 1139
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1139)

# Test 5892
# --- translated method: test5892 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
int0 = 2390
intArray0[0] = 2390
intArray0[1] = 1139
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1139)
int1 = multidimensionalCounter0.getCount(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter_Iterator0.getCounts()

# Test 4499
# --- translated method: test4499 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 2390
intArray0[1] = 1139
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1139)

# Test 5281
# --- translated method: test5281 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 2390
int0 = 1158
intArray0[1] = 1158
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1158)

# Test 2475
# --- translated method: test2475 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
int0 = 2390
intArray0[0] = 2390
intArray0[1] = 1139
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1139)
int1 = multidimensionalCounter0.getCount(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter_Iterator1.getCounts()

# Test 3576
# --- translated method: test3576 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 7
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(0)

# Test 3515
# --- translated method: test3515 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 7
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
int0 = multidimensionalCounter0.getDimension()
intArray2 = multidimensionalCounter0.getSizes()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
intArray3 = multidimensionalCounter_Iterator0.getCounts()

# Test 2386
# --- translated method: test2386 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 7
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(0)

# Test 7952
# --- translated method: test7952 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 199
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = 1
intArray1 = multidimensionalCounter0.getCounts(1)

# Test 38129
# --- translated method: test38129 ---
intArray0 = JArrayJObject((5), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4089
intArray0[2] = (-249)
intArray0[3] = (-2145680976)
intArray0[4] = 306
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
intArray1 = multidimensionalCounter0.getCounts(1)

# Test 17442
# --- translated method: test17442 ---
intArray0 = JArrayJObject((5), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4089
intArray0[2] = 306
intArray0[3] = (-2145680976)
intArray0[4] = 306
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
intArray1 = multidimensionalCounter0.getCounts(306)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
intArray2 = multidimensionalCounter0.getCounts(1)

# Test 137
# --- translated method: test137 ---
intArray0 = JArrayJObject((5), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 1
intArray0[2] = 1
intArray0[3] = 4073
intArray0[4] = 4073
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
intArray1 = multidimensionalCounter0.getCounts(1)
