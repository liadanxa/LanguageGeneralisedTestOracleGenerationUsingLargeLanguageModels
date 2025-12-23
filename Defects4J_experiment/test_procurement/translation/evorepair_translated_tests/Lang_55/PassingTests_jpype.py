# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_55\PassingTests.java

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

# Test 2367
# --- translated method: test2367 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 78
# --- translated method: test78 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
stopWatch0.start()
stopWatch0.stop()

# Test 35161
# --- translated method: test35161 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 33630
# --- translated method: test33630 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.stop()

# Test 27406
# --- translated method: test27406 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 35073
# --- translated method: test35073 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 2618
# --- translated method: test2618 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 17961
# --- translated method: test17961 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
stopWatch0.stop()

# Test 18747
# --- translated method: test18747 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()

# Test 27881
# --- translated method: test27881 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.stop()

# Test 30133
# --- translated method: test30133 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 32290
# --- translated method: test32290 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 643
# --- translated method: test643 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 36385
# --- translated method: test36385 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 36197
# --- translated method: test36197 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.stop()

# Test 35708
# --- translated method: test35708 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 31921
# --- translated method: test31921 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 32685
# --- translated method: test32685 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 32633
# --- translated method: test32633 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 26580
# --- translated method: test26580 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 31969
# --- translated method: test31969 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 25381
# --- translated method: test25381 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
stopWatch0.start()
stopWatch0.split()
stopWatch0.split()
stopWatch0.stop()

# Test 469
# --- translated method: test469 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 34422
# --- translated method: test34422 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 29137
# --- translated method: test29137 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
stopWatch0.stop()

# Test 30689
# --- translated method: test30689 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 34865
# --- translated method: test34865 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
stopWatch0.stop()

# Test 1402
# --- translated method: test1402 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 1110
# --- translated method: test1110 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.split()
stopWatch0.stop()

# Test 10
# --- translated method: test10 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.split()
stopWatch0.stop()

# Test 34810
# --- translated method: test34810 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 33797
# --- translated method: test33797 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 34692
# --- translated method: test34692 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 34720
# --- translated method: test34720 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 4236
# --- translated method: test4236 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
string0 = stopWatch0.toString()
string1 = stopWatch0.toString()
stopWatch0.stop()

# Test 999
# --- translated method: test999 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
string1 = stopWatch0.toString()
stopWatch0.stop()

# Test 32513
# --- translated method: test32513 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
string0 = stopWatch1.toString()
stopWatch1.stop()

# Test 32582
# --- translated method: test32582 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()
stopWatch0.suspend()
string0 = stopWatch1.toString()
string1 = stopWatch1.toString()
stopWatch0.stop()

# Test 29404
# --- translated method: test29404 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1.stop()

# Test 22481
# --- translated method: test22481 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
string0 = stopWatch1.toString()
stopWatch1.stop()

# Test 31663
# --- translated method: test31663 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 30356
# --- translated method: test30356 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 3109
# --- translated method: test3109 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
string1 = stopWatch0.toString()
stopWatch0.start()
string2 = stopWatch0.toString()
stopWatch1 = StopWatch()
stopWatch0.suspend()
stopWatch0.stop()

# Test 708
# --- translated method: test708 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 31888
# --- translated method: test31888 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 32570
# --- translated method: test32570 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 32354
# --- translated method: test32354 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 29362
# --- translated method: test29362 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.reset()
stopWatch1.start()
stopWatch1.stop()

# Test 88
# --- translated method: test88 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
stopWatch0.start()
stopWatch0.stop()

# Test 24111
# --- translated method: test24111 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 15315
# --- translated method: test15315 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 30488
# --- translated method: test30488 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 30339
# --- translated method: test30339 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()

# Test 29871
# --- translated method: test29871 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 14
# --- translated method: test14_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch0.stop()

# Test 21349
# --- translated method: test21349 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
stopWatch0.suspend()
stopWatch1.stop()

# Test 33370
# --- translated method: test33370 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 2003
# --- translated method: test2003 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.suspend()
string0 = stopWatch1.toString()
stopWatch0.stop()

# Test 1063
# --- translated method: test1063 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch0.stop()

# Test 29069
# --- translated method: test29069 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 28449
# --- translated method: test28449 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 33812
# --- translated method: test33812 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 33518
# --- translated method: test33518 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 34278
# --- translated method: test34278 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 3605
# --- translated method: test3605 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 827
# --- translated method: test827 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 35539
# --- translated method: test35539 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 34085
# --- translated method: test34085 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.start()
stopWatch0.stop()

# Test 35240
# --- translated method: test35240 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 34895
# --- translated method: test34895 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.start()
stopWatch0.stop()

# Test 54
# --- translated method: test54_dup1 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
stopWatch0.start()
stopWatch0.split()
stopWatch0.stop()

# Test 12
# --- translated method: test12_dup2 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
long1 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 34661
# --- translated method: test34661 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 34660
# --- translated method: test34660 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 32305
# --- translated method: test32305 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 34345
# --- translated method: test34345 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 3484
# --- translated method: test3484 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
string0 = stopWatch0.toString()
stopWatch0.stop()

# Test 1832
# --- translated method: test1832 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 160
# --- translated method: test160 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 36756
# --- translated method: test36756 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 34469
# --- translated method: test34469 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 36667
# --- translated method: test36667 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 72
# --- translated method: test72 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch0.stop()

# Test 30871
# --- translated method: test30871 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()
stopWatch0.stop()

# Test 29539
# --- translated method: test29539 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
stopWatch1.stop()

# Test 24741
# --- translated method: test24741 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 1823
# --- translated method: test1823 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
long0 = stopWatch0.getTime()
long1 = stopWatch0.getTime()
stopWatch0.stop()

# Test 166
# --- translated method: test166 ---
stopWatch0 = StopWatch()
stopWatch0.start()
long0 = stopWatch0.getTime()
string0 = stopWatch0.toString()
stopWatch0.stop()

# Test 22634
# --- translated method: test22634 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch1 = StopWatch()
stopWatch1.start()
string1 = stopWatch0.toString()
stopWatch1.suspend()
stopWatch0.stop()

# Test 32266
# --- translated method: test32266 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 34248
# --- translated method: test34248 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 32032
# --- translated method: test32032 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 2689
# --- translated method: test2689 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 4
# --- translated method: test4_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 35918
# --- translated method: test35918 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 35710
# --- translated method: test35710 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()

# Test 32669
# --- translated method: test32669 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 35126
# --- translated method: test35126 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()

# Test 34625
# --- translated method: test34625 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()

# Test 35883
# --- translated method: test35883 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
