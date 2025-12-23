# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_56\FailingTests.java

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

# Test 23693
# --- translated method: test23693 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = (-1)
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter_Iterator0.getCounts()
intArray2 = multidimensionalCounter0.getSizes()
intArray3 = multidimensionalCounter0.getCounts(1)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -598 out of [0, 113,967,104] range
multidimensionalCounter0.getCounts((-598))

# Test 23565
# --- translated method: test23565 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = (-1)
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter_Iterator0.getCounts()
intArray2 = multidimensionalCounter0.getCounts(1)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 2,140,110,848 out of [0, 113,967,104] range
multidimensionalCounter0.getCounts(2140110848)

# Test 18214
# --- translated method: test18214 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = (-1)
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter_Iterator0.getCounts()
intArray2 = multidimensionalCounter0.getCounts(1)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -598 out of [0, 113,967,104] range
multidimensionalCounter0.getCounts((-598))

# Test 21622
# --- translated method: test21622 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(10918)

# Test 840
# --- translated method: test840 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = 1109517808
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(1500)

# Test 15364
# --- translated method: test15364 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(1109517808)

# Test 14206
# --- translated method: test14206 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-3157)
intArray0[1] = 134
intArray0[2] = (-3405)
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = JArrayJObject((3), JClass("JInt"))
intArray1[0] = (-3405)
intArray1[1] = 134
intArray1[2] = (-3405)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter2 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter2.getSizes()
multidimensionalCounter3 = MultidimensionalCounter(intArray2)
multidimensionalCounter_Iterator0 = multidimensionalCounter3.iterator()
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter2.getCounts(138)

# Test 14077
# --- translated method: test14077 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(1109517808)

# Test 14056
# --- translated method: test14056 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-3157)
intArray0[1] = 134
int0 = (-3405)
intArray0[2] = (-3405)
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = JArrayJObject((3), JClass("JInt"))
intArray1[0] = (-3405)
intArray1[1] = 134
intArray1[2] = (-3405)
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter1.getCounts(134)

# Test 13946
# --- translated method: test13946 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-3157)
intArray0[1] = 134
intArray0[2] = (-3405)
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = JArrayJObject((3), JClass("JInt"))
intArray1[0] = (-3405)
intArray1[1] = 134
intArray1[2] = (-3405)
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter1.getCounts(134)

# Test 5168
# --- translated method: test5168 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = 1109517808
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(48535758)

# Test 14232
# --- translated method: test14232 ---
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[6] = 2064
intArray0[4] = (-174)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArrayJObject((1), JClass("JInt"))
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(484)

# Test 12947
# --- translated method: test12947 ---
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[6] = 2064
intArray0[1] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArrayJObject((1), JClass("JInt"))
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter0.getSizes()
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter1.getCounts(64)

# Test 12904
# --- translated method: test12904 ---
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[6] = 2064
intArray0[4] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArrayJObject((1), JClass("JInt"))
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
string0 = multidimensionalCounter0.toString()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(484)

# Test 11897
# --- translated method: test11897 ---
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[6] = 2064
intArray0[4] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArrayJObject((1), JClass("JInt"))
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(177)

# Test 11042
# --- translated method: test11042 ---
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[6] = 2064
intArray0[4] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArrayJObject((1), JClass("JInt"))
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(484)

# Test 4761
# --- translated method: test4761 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = (-6)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(48685443)

# Test 9692
# --- translated method: test9692 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = (-6)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(48685443)

# Test 14330
# --- translated method: test14330 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = (-1)
intArray0[2] = (-1)
intArray0[3] = (-1)
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 69 out of [0, 1] range
multidimensionalCounter1.getCounts(69)

# Test 14235
# --- translated method: test14235 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = 628
intArray0[1] = 189
intArray0[2] = 808
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(808)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -234 out of [0, 95,903,136] range
multidimensionalCounter0.getCounts((-234))

# Test 13945
# --- translated method: test13945 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-1)
intArray1 = JArrayJObject((2), JClass("JInt"))
intArray1[0] = 10
intArray1[1] = 10
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 2,274 out of [0, 100] range
multidimensionalCounter0.getCounts(2274)

# Test 11313
# --- translated method: test11313 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = 1109517808
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(0)

# Test 13591
# --- translated method: test13591 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-1)
intArray1 = JArrayJObject((2), JClass("JInt"))
intArray1[0] = 14
intArray1[1] = 14
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter0.getCounts(14)
intArray3 = multidimensionalCounter0.getCounts(71)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 1,566 out of [0, 196] range
multidimensionalCounter0.getCounts(1566)

# Test 11238
# --- translated method: test11238 ---
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[6] = 2064
intArray0[4] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 0
intArray1 = JArrayJObject((1), JClass("JInt"))
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(180)

# Test 13634
# --- translated method: test13634 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(272)

# Test 7253
# --- translated method: test7253 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-1)
intArray1 = JArrayJObject((2), JClass("JInt"))
intArray1[0] = 14
intArray1[1] = 14
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
intArray2 = multidimensionalCounter0.getCounts(0)
intArray3 = multidimensionalCounter0.getCounts(14)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 2,119 out of [0, 196] range
multidimensionalCounter0.getCounts(2119)

# Test 14271
# --- translated method: test14271 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = (-6)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getSize()
intArray1 = multidimensionalCounter0.getCounts(0)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 1,592,524,800 out of [0, 1,592,524,800] range
multidimensionalCounter0.getCounts(1592524800)

# Test 12312
# --- translated method: test12312 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(1109517808)

# Test 14110
# --- translated method: test14110 ---
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[6] = 2064
intArray0[4] = (-190)
intArray0[2] = 2064
intArray0[3] = 484
intArray0[4] = 2064
intArray0[5] = 180
intArray0[6] = 180
intArray1 = JArrayJObject((1), JClass("JInt"))
intArray1[0] = 2064
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 2,064 out of [0, 2,064] range
multidimensionalCounter0.getCounts(2064)

# Test 4676
# --- translated method: test4676 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = (-1)
int0 = 14
intArray1 = JArrayJObject((2), JClass("JInt"))
intArray1[0] = 14
intArray1[1] = 14
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 2,119 out of [0, 196] range
multidimensionalCounter0.getCounts(2119)

# Test 2861
# --- translated method: test2861 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = 1109517808
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter1.getCounts(48535758)

# Test 2234
# --- translated method: test2234 ---
intArray0 = JArrayJObject((5), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = 2
intArray0[2] = 220
intArray0[3] = 313
intArray0[4] = (-49755300)
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(220)

# Test 966
# --- translated method: test966 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = 1109517808
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 1,109,517,808 out of [0, 179,306,496] range
multidimensionalCounter0.getCounts(1109517808)

# Test 793
# --- translated method: test793 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getCounts(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(10918)

# Test 750
# --- translated method: test750 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = 1109517808
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -2,024,806,450 out of [0, 179,306,496] range
multidimensionalCounter0.getCounts((-2024806450))

# Test 131
# --- translated method: test131 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1)
intArray0[1] = 1109517808
intArray0[2] = (-598)
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -1 out of [0, 179,306,496] range
multidimensionalCounter0.getCounts((-1))

# Test 6363
# --- translated method: test6363 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1155
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -866 out of [0, 1,155] range
multidimensionalCounter0.getCounts((-866))

# Test 3
# --- translated method: test3 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-6)
intArray0[1] = (-6)
intArray0[2] = 1109517808
intArray0[3] = 2140110848
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(10918)

# Test 29726
# --- translated method: test29726 ---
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
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.Iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter1.getCounts(1817)

# Test 72320
# --- translated method: test72320 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 1
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
integer1 = multidimensionalCounter_Iterator0.next()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter1.getCounts(0)
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator3 = multidimensionalCounter1.Iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
integer2 = Integer(1)
integer3 = multidimensionalCounter_Iterator0.next()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 1 out of [0, 1] range
multidimensionalCounter0.getCounts(1)

# Test 70083
# --- translated method: test70083 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 1
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
integer1 = multidimensionalCounter_Iterator0.next()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter1.getCounts(0)
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator3 = multidimensionalCounter1.Iterator()
multidimensionalCounter_Iterator4 = multidimensionalCounter0.Iterator()
integer2 = multidimensionalCounter_Iterator4.next()
boolean0 = multidimensionalCounter_Iterator4.hasNext()
integer3 = Integer(1049)
multidimensionalCounter2 = MultidimensionalCounter(intArray0)
integer4 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator3.hasNext()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 1,444 out of [0, 1] range
multidimensionalCounter0.getCounts(1444)

# Test 27786
# --- translated method: test27786 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 1
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
integer1 = multidimensionalCounter_Iterator0.next()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter1.getCounts(0)
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator3 = multidimensionalCounter1.Iterator()
multidimensionalCounter_Iterator4 = multidimensionalCounter0.Iterator()
integer2 = multidimensionalCounter_Iterator4.next()
boolean0 = multidimensionalCounter_Iterator4.hasNext()
integer3 = Integer(1049)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -2,592 out of [0, 1] range
multidimensionalCounter0.getCounts((-2592))

# Test 68021
# --- translated method: test68021 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1112
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(276)

# Test 71054
# --- translated method: test71054 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1099
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
integer0 = Integer.valueOf(1099)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(136)

# Test 15020
# --- translated method: test15020 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1177
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter2 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter2.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter2.Iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
int0 = multidimensionalCounter1.getSize()
intArray1 = multidimensionalCounter1.getSizes()
multidimensionalCounter3 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 1,177 out of [0, 1,177] range
multidimensionalCounter3.getCounts(1177)

# Test 3674
# --- translated method: test3674 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1266
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getSize()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 1,266 out of [0, 1,266] range
multidimensionalCounter1.getCounts(1266)

# Test 3380
# --- translated method: test3380 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 4184
intArray0[1] = 1266
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getSize()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 17,656,804 out of [0, 5,296,944] range
multidimensionalCounter0.getCounts(17656804)

# Test 3027
# --- translated method: test3027 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 4202
intArray0[1] = 1266
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
int0 = multidimensionalCounter0.getSize()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
int1 = multidimensionalCounter_Iterator0.getCount()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -1,775 out of [0, 5,319,732] range
multidimensionalCounter0.getCounts((-1775))

# Test 6
# --- translated method: test6 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1220
intArray0[1] = 4130
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(1220)

# Test 6971
# --- translated method: test6971 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1220
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(16)

# Test 8899
# --- translated method: test8899 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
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
multidimensionalCounter1.getCounts(157)

# Test 7449
# --- translated method: test7449 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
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
multidimensionalCounter1.getCounts(2525)

# Test 6007
# --- translated method: test6007 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray1 = JArrayJObject((4), JClass("JInt"))
intArray1[0] = (-49546035)
intArray1[1] = 1
intArray1[2] = 122
intArray1[3] = (-49675528)
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
integer0 = Integer(1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(775)

# Test 5820
# --- translated method: test5820 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray1 = JArrayJObject((4), JClass("JInt"))
int0 = (-49546035)
intArray1[0] = (-49546035)
intArray1[1] = 1
int1 = 122
intArray1[2] = 122
intArray1[3] = (-49675528)
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getSizes()
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(1)

# Test 5811
# --- translated method: test5811 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray1 = JArrayJObject((4), JClass("JInt"))
intArray1[0] = (-49546035)
intArray1[1] = 1
int0 = 122
intArray1[2] = 122
intArray1[3] = (-49675528)
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
integer0 = Integer(4128)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getSizes()
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(1)

# Test 5579
# --- translated method: test5579 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray1 = JArrayJObject((4), JClass("JInt"))
int0 = (-49546035)
intArray1[0] = (-49546035)
intArray1[1] = 1
int1 = 122
intArray1[2] = 122
intArray1[3] = (-49675528)
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
integer0 = Integer(4128)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray2 = multidimensionalCounter0.getSizes()
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(1)

# Test 4669
# --- translated method: test4669 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray1 = JArrayJObject((4), JClass("JInt"))
intArray1[0] = (-49546035)
intArray1[1] = 1
intArray1[2] = 122
intArray1[3] = (-49675528)
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
integer0 = Integer(1)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(122)

# Test 8829
# --- translated method: test8829 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
integer1 = Integer(116)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator()
intArray1 = multidimensionalCounter1.getCounts(0)
int0 = multidimensionalCounter1.getCount(intArray1)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
spliterator0 = multidimensionalCounter1.spliterator()
intArray2 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -2,063,320,711 out of [0, 4,108] range
multidimensionalCounter0.getCounts((-2063320711))

# Test 7276
# --- translated method: test7276 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
integer1 = Integer(116)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator()
intArray1 = multidimensionalCounter1.getCounts(0)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
intArray2 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -2,063,320,711 out of [0, 4,108] range
multidimensionalCounter0.getCounts((-2063320711))

# Test 8864
# --- translated method: test8864 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1220
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(16)

# Test 2876
# --- translated method: test2876 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray1 = JArrayJObject((4), JClass("JInt"))
int0 = (-49546035)
intArray1[0] = (-49546035)
intArray1[1] = 1
int1 = 122
intArray1[2] = 122
intArray1[3] = (-49675528)
multidimensionalCounter0 = MultidimensionalCounter(intArray1)
integer0 = Integer(4128)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray1)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter0.getCounts(1)

# Test 1222
# --- translated method: test1222 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -1,798 out of [0, 4,108] range
multidimensionalCounter0.getCounts((-1798))

# Test 739
# --- translated method: test739 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 4,108 out of [0, 4,108] range
multidimensionalCounter1.getCounts(4108)

# Test 3
# --- translated method: test3_dup1 ---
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
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.Iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter1.getCounts(1817)

# Test 6
# --- translated method: test6_dup1 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1112
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(276)

# Test 5379
# --- translated method: test5379 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
multidimensionalCounter2 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 4,108 out of [0, 4,108] range
multidimensionalCounter1.getCounts(4108)

# Test 5349
# --- translated method: test5349 ---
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
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -3,584 out of [0, 4,108] range
multidimensionalCounter0.getCounts((-3584))

# Test 5751
# --- translated method: test5751 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter1.getCounts(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(2521)

# Test 5683
# --- translated method: test5683 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1099
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(191)

# Test 3813
# --- translated method: test3813 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter0.Iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer0 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(1817)

# Test 3810
# --- translated method: test3810 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter2 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator1 = multidimensionalCounter2.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter2.Iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
integer1 = multidimensionalCounter_Iterator0.next()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.iterator()
boolean1 = multidimensionalCounter_Iterator3.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter1.getCounts(1410)

# Test 693
# --- translated method: test693 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1099
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
integer0 = Integer.valueOf(1099)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(136)

# Test 1476
# --- translated method: test1476 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1220
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(1220)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(87)

# Test 1593
# --- translated method: test1593 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(32)

# Test 653
# --- translated method: test653 ---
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
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.Iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter1.getCounts(1817)

# Test 483
# --- translated method: test483 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
spliterator0 = multidimensionalCounter0.spliterator()
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter1.Iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator3 = multidimensionalCounter0.Iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter1.getCounts(1817)

# Test 397
# --- translated method: test397 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = 1
intArray0[1] = 4108
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
integer0 = Integer(4108)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
intArray1 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter0.Iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
integer1 = multidimensionalCounter_Iterator1.next()
boolean1 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(1817)

# Test 3879
# --- translated method: test3879 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1220
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(16)

# Test 1948
# --- translated method: test1948 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1099
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
integer0 = Integer.valueOf(1099)
spliterator0 = multidimensionalCounter0.spliterator()
intArray1 = multidimensionalCounter0.getCounts(1)
boolean1 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator1 = multidimensionalCounter0.Iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -1,112 out of [0, 1,099] range
multidimensionalCounter1.getCounts((-1112))

# Test 974
# --- translated method: test974 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1099
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
integer0 = multidimensionalCounter_Iterator0.next()
integer1 = multidimensionalCounter_Iterator0.next()
int0 = multidimensionalCounter0.getDimension()
intArray1 = multidimensionalCounter0.getCounts(1)
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 2,693 out of [0, 1,099] range
multidimensionalCounter0.getCounts(2693)

# Test 6
# --- translated method: test6_dup2 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 1112
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(276)

# Test 12678
# --- translated method: test12678 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1667)
intArray0[1] = 777
intArray0[2] = 1085
intArray0[3] = 2
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(2)
intArray2 = multidimensionalCounter0.getCounts(777)
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter1.Iterator()
intArray3 = multidimensionalCounter_Iterator0.getCounts()
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
intArray4 = multidimensionalCounter_Iterator1.getCounts()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -911 out of [0, 1,484,255,266] range
multidimensionalCounter1.getCounts((-911))

# Test 33698
# --- translated method: test33698 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1651)
intArray0[1] = (-1651)
intArray0[2] = 1046
intArray0[3] = 2
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.Iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -1,651 out of [0, 1,407,408,396] range
multidimensionalCounter1.getCounts((-1651))

# Test 33656
# --- translated method: test33656 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1651)
intArray0[1] = (-1651)
intArray0[2] = 1046
intArray0[3] = 2
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator1 = multidimensionalCounter1.Iterator()
multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator()
boolean0 = multidimensionalCounter_Iterator2.hasNext()
multidimensionalCounter_Iterator3 = multidimensionalCounter1.iterator()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# -4,659 out of [0, 1,407,408,396] range
multidimensionalCounter0.getCounts((-4659))

# Test 32566
# --- translated method: test32566 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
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
multidimensionalCounter_Iterator1 = multidimensionalCounter1.Iterator()
boolean0 = multidimensionalCounter_Iterator1.hasNext()
multidimensionalCounter3 = MultidimensionalCounter(intArray0)
int0 = multidimensionalCounter0.getCount(intArray3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter3.getCounts(18)

# Test 31718
# --- translated method: test31718 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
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
multidimensionalCounter0.getCounts(163)

# Test 29697
# --- translated method: test29697 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 617
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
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
multidimensionalCounter0.getCounts(273)

# Test 32147
# --- translated method: test32147 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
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
multidimensionalCounter0.getCounts(2930)

# Test 30095
# --- translated method: test30095 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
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
multidimensionalCounter0.getCounts(80)

# Test 29609
# --- translated method: test29609 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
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
multidimensionalCounter0.getCounts(2930)

# Test 33356
# --- translated method: test33356 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = (-1651)
intArray0[1] = (-1651)
intArray0[2] = 1046
intArray0[3] = 2
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
integer0 = multidimensionalCounter_Iterator0.next()
multidimensionalCounter1 = MultidimensionalCounter(intArray0)
boolean0 = multidimensionalCounter_Iterator0.hasNext()
multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator()
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
multidimensionalCounter1.getCounts(399)

# Test 23244
# --- translated method: test23244 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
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
multidimensionalCounter0.getCounts(154)

# Test 33515
# --- translated method: test33515 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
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
multidimensionalCounter0.getCounts(3103)

# Test 33811
# --- translated method: test33811 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 624
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(160)

# Test 33359
# --- translated method: test33359 ---
intArray0 = JArrayJObject((4), JClass("JInt"))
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
multidimensionalCounter0.getCounts(6)

# Test 32973
# --- translated method: test32973 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 624
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(18)

# Test 33320
# --- translated method: test33320 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 636
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(353)

# Test 18954
# --- translated method: test18954 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 617
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
intArray1 = multidimensionalCounter0.getCounts(1)
intArray2 = multidimensionalCounter0.getCounts(1)
multidimensionalCounter1 = MultidimensionalCounter(intArray2)
multidimensionalCounter2 = MultidimensionalCounter(intArray1)
multidimensionalCounter_Iterator0 = multidimensionalCounter2.Iterator()
intArray3 = multidimensionalCounter_Iterator0.getCounts()
integer0 = multidimensionalCounter_Iterator0.next()
integer1 = Integer(2914)
boolean0 = multidimensionalCounter_Iterator0.hasNext()
int0 = multidimensionalCounter0.getSize()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 617 out of [0, 617] range
multidimensionalCounter0.getCounts(617)

# Test 4835
# --- translated method: test4835 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 617
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
intArray1 = multidimensionalCounter_Iterator0.getCounts()
boolean0 = multidimensionalCounter_Iterator0.hasNext()
# Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
# 617 out of [0, 617] range
multidimensionalCounter0.getCounts(617)

# Test 2931
# --- translated method: test2931 ---
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 617
multidimensionalCounter0 = MultidimensionalCounter(intArray0)
spliterator0 = multidimensionalCounter0.spliterator()
multidimensionalCounter_Iterator0 = multidimensionalCounter0.Iterator()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
multidimensionalCounter0.getCounts(49)
