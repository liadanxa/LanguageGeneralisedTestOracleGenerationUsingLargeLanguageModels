# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_55\FailingTests.java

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
from org.apache.commons.lang.time import StopWatch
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

# Test 5813
# --- translated method: test5813 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 2343
# --- translated method: test2343 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 57576
# --- translated method: test57576 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch1.start()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
stopWatch2.start()
stopWatch2.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 56714
# --- translated method: test56714 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 56028
# --- translated method: test56028 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
stopWatch2.start()
stopWatch2.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch2.stop()

# Test 55158
# --- translated method: test55158 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
stopWatch2.start()
stopWatch2.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch2.stop()

# Test 48778
# --- translated method: test48778 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
stopWatch2.start()
stopWatch2.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 59452
# --- translated method: test59452 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch1 = StopWatch()
string1 = stopWatch0.toString()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch2.stop()

# Test 58955
# --- translated method: test58955 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch0.toString()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch1.reset()
stopWatch2 = StopWatch()
stopWatch2.reset()
stopWatch2.start()
stopWatch2.stop()
stopWatch3 = StopWatch()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch3.stop()

# Test 58657
# --- translated method: test58657 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch0.toString()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch2.stop()

# Test 49779
# --- translated method: test49779 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.reset()
stopWatch1.start()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 6
# --- translated method: test6 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 34607
# --- translated method: test34607 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.suspend()
stopWatch0.unsplit()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
stopWatch0.stop()

# Test 35466
# --- translated method: test35466 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 32671
# --- translated method: test32671 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 27567
# --- translated method: test27567 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch0.start()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 31583
# --- translated method: test31583 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
long0 = stopWatch1.getTime()
stopWatch1.start()
stopWatch1.split()
stopWatch1.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 35371
# --- translated method: test35371 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 8498
# --- translated method: test8498 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
string0 = stopWatch0.toSplitString()
stopWatch0.suspend()
stopWatch0.unsplit()
long0 = stopWatch0.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
stopWatch0.stop()

# Test 6749
# --- translated method: test6749 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
long0 = stopWatch0.getTime()
string0 = stopWatch0.toString()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 22
# --- translated method: test22 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 32784
# --- translated method: test32784 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 31579
# --- translated method: test31579 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.stop()
string0 = stopWatch1.toString()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 28519
# --- translated method: test28519 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 1580
# --- translated method: test1580 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
long0 = stopWatch0.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 4
# --- translated method: test4 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 36702
# --- translated method: test36702 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
stopWatch2 = StopWatch()
string0 = stopWatch2.toString()
long0 = stopWatch2.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 33027
# --- translated method: test33027 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
long0 = stopWatch0.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 34498
# --- translated method: test34498 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 34815
# --- translated method: test34815 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 4459
# --- translated method: test4459 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 20
# --- translated method: test20 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 24998
# --- translated method: test24998 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.stop()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 32522
# --- translated method: test32522 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 26529
# --- translated method: test26529 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 31846
# --- translated method: test31846 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 31540
# --- translated method: test31540 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 32581
# --- translated method: test32581 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.suspend()
stopWatch0.unsplit()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
stopWatch0.stop()

# Test 4416
# --- translated method: test4416 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.suspend()
long0 = stopWatch0.getTime()
stopWatch0.unsplit()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
stopWatch0.stop()

# Test 35159
# --- translated method: test35159 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch1.start()
stopWatch0.suspend()
string1 = stopWatch0.toString()
stopWatch1.stop()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 24910
# --- translated method: test24910 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 32967
# --- translated method: test32967 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 35228
# --- translated method: test35228 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 35107
# --- translated method: test35107 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 12
# --- translated method: test12 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 35685
# --- translated method: test35685 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop_original()
stopWatch1 = StopWatch()
long0 = stopWatch1.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 34974
# --- translated method: test34974 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 31962
# --- translated method: test31962 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 35426
# --- translated method: test35426 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
long0 = stopWatch1.getTime()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 35380
# --- translated method: test35380 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 8
# --- translated method: test8 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 17885
# --- translated method: test17885 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
string0 = stopWatch1.toString()
stopWatch0.stop()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 25042
# --- translated method: test25042 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch2 = StopWatch()
string0 = stopWatch2.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch2.stop()

# Test 29697
# --- translated method: test29697 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
string0 = stopWatch1.toString()
stopWatch1.stop()
stopWatch0.suspend()
stopWatch2 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch2.stop()

# Test 58
# --- translated method: test58 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 33846
# --- translated method: test33846 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 32054
# --- translated method: test32054 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()
stopWatch0.stop()
long0 = stopWatch0.getTime()
stopWatch2 = StopWatch()
stopWatch2.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 22951
# --- translated method: test22951 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 32824
# --- translated method: test32824 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 33643
# --- translated method: test33643 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch1.start()
stopWatch1.reset()
stopWatch1.start()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 28739
# --- translated method: test28739 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop_original()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 33431
# --- translated method: test33431 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 31400
# --- translated method: test31400 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop_original()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 14
# --- translated method: test14 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 2419
# --- translated method: test2419 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 31063
# --- translated method: test31063 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 30882
# --- translated method: test30882 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 29649
# --- translated method: test29649 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 29255
# --- translated method: test29255 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch2 = StopWatch()
string0 = stopWatch2.toString()
stopWatch2.reset()
stopWatch1.start()
stopWatch3 = StopWatch()
long0 = stopWatch2.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch3.stop()

# Test 30059
# --- translated method: test30059 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 31225
# --- translated method: test31225 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 2279
# --- translated method: test2279 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
string0 = stopWatch0.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 54
# --- translated method: test54 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 22
# --- translated method: test22_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 12
# --- translated method: test12_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 7610
# --- translated method: test7610 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 34763
# --- translated method: test34763 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 33655
# --- translated method: test33655 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
string0 = stopWatch0.toString()
stopWatch0.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 27855
# --- translated method: test27855 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 32735
# --- translated method: test32735 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 34471
# --- translated method: test34471 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 26
# --- translated method: test26 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
string0 = stopWatch0.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 1198
# --- translated method: test1198 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 34889
# --- translated method: test34889 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch2 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 32019
# --- translated method: test32019 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 33577
# --- translated method: test33577 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch2 = StopWatch()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 34265
# --- translated method: test34265 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 5803
# --- translated method: test5803 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.split()
long0 = stopWatch0.getTime()
stopWatch0.suspend()
stopWatch1 = StopWatch()
long1 = stopWatch0.getTime()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 1415
# --- translated method: test1415 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.split()
string0 = stopWatch0.toSplitString()
long0 = stopWatch0.getTime()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 64
# --- translated method: test64 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 36785
# --- translated method: test36785 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch2 = StopWatch()
string0 = stopWatch2.toString()
stopWatch0.stop()
stopWatch1.reset()
stopWatch2.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 36740
# --- translated method: test36740 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 35426
# --- translated method: test35426_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 33736
# --- translated method: test33736 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.start()
stopWatch0.stop()
stopWatch1.suspend()
stopWatch2 = StopWatch()
stopWatch1.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch2.stop()

# Test 32844
# --- translated method: test32844 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch0.start()
stopWatch1.start()
stopWatch0.stop()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 36448
# --- translated method: test36448 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch0.stop()
stopWatch1.reset()
stopWatch1.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch1.stop()

# Test 32507
# --- translated method: test32507 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 8
# --- translated method: test8_dup1 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 33481
# --- translated method: test33481 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()

# Test 33458
# --- translated method: test33458 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop_original()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
stopWatch0.stop()
