# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_50b\PassingTests.java

from java.io import File
from java.io import StringWriter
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
from java.nio import CharBuffer
from java.nio.charset import Charset
from java.text import ChoiceFormat
from java.text import DateFormat
from java.text import DateFormatSymbols
from java.text import DecimalFormat
from java.text import DecimalFormatSymbols
from java.text import FieldPosition
from java.text import Format
from java.text import NumberFormat
from java.text import ParsePosition
from java.text import SimpleDateFormat
from java.time import Clock
from java.time import Instant
from java.time import LocalDate
from java.time import OffsetTime
from java.time import ZoneId
from java.time import ZoneOffset
from java.time import ZonedDateTime
from java.time.chrono import HijrahDate
from java.time.chrono import MinguoDate
from java.time.zone import ZoneRules
from java.util import ArrayList
from java.util import Calendar
from java.util import Collection
from java.util import Collections
from java.util import Date
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import LinkedHashSet
from java.util import LinkedList
from java.util import List
from java.util import Locale
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from org.apache.commons.lang.time import FastDateFormat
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
from sun.util.calendar import ZoneInfo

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

# Test 70
# --- translated method: test70 ---
int0 = 0
locale0 = Locale.JAPANESE
string0 = locale0.getDisplayCountry(JObject(None, JClass("java.util.Locale")))
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
fastDateFormat1 = FastDateFormat.getDateInstance(3, JObject(None, JClass("java.util.TimeZone")), locale0)

# Test 48
# --- translated method: test48 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.ITALY
mockSimpleDateFormat0 = SimpleDateFormat("", locale0)
timeZone0 = mockSimpleDateFormat0.getTimeZone()
fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0)

# Test 62
# --- translated method: test62 ---
fastDateFormat0 = FastDateFormat.getInstance()
timeZone0 = TimeZone.getTimeZone("")
locale0 = Locale.JAPAN
fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0, locale0)

# Test 1833
# --- translated method: test1833 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)

# Test 2388
# --- translated method: test2388 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)

# Test 2297
# --- translated method: test2297 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)

# Test 2290
# --- translated method: test2290 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
locale0 = Locale.PRC
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1627
# --- translated method: test1627 ---
int0 = 3
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)

# Test 1827
# --- translated method: test1827 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0)
timeZone1 = fastDateFormat0.getTimeZone()
locale1 = fastDateFormat0.getLocale()
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat1 = FastDateFormat.getDateInstance_original(0)
mockGregorianCalendar0 = GregorianCalendar(timeZone0)
timeZone2 = TimeZone.getDefault()
locale2 = Locale.JAPANESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, timeZone1, locale2)

# Test 1689
# --- translated method: test1689 ---
string0 = "The validated array is empty"
simpleTimeZone0 = SimpleTimeZone((-1840), "The validated array is empty", 0, 0, 0, 0, 0, 0, 1, (-1840))
fastDateFormat0 = FastDateFormat.getDateInstance(0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))

# Test 2026
# --- translated method: test2026 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)

# Test 2168
# --- translated method: test2168 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)

# Test 1822
# --- translated method: test1822 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)

# Test 2314
# --- translated method: test2314 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)

# Test 738
# --- translated method: test738 ---
int0 = 0
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 616
# --- translated method: test616 ---
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 533
# --- translated method: test533 ---
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 398
# --- translated method: test398 ---
int0 = 0
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 315
# --- translated method: test315 ---
timeZone0 = TimeZone.getDefault()
string0 = timeZone0.getDisplayName(False, 0)
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0)
timeZone1 = fastDateFormat0.getTimeZone()
locale1 = fastDateFormat0.getLocale()
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat1 = FastDateFormat.getDateInstance_original(0)
mockGregorianCalendar0 = GregorianCalendar(timeZone0)
stringBuffer0 = fastDateFormat0.applyRules(mockGregorianCalendar0, JObject(None, JClass("StringBuffer")))
timeZone2 = TimeZone.getDefault()
locale2 = Locale.JAPANESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, timeZone1, locale2)

# Test 96
# --- translated method: test96 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.GERMANY
fastDateFormat1 = FastDateFormat.getDateInstance(2, locale0)

# Test 26
# --- translated method: test26 ---
fastDateFormat0 = FastDateFormat.getInstance()
mockDate0 = Date()
timeZone0 = TimeZone.getDefault()
fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0)

# Test 22
# --- translated method: test22 ---
timeZone0 = TimeZone.getDefault()
string0 = timeZone0.getDisplayName(False, 0)
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0)
timeZone1 = fastDateFormat0.getTimeZone()
locale1 = fastDateFormat0.getLocale()
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat1 = FastDateFormat.getDateInstance_original(0)
string1 = fastDateFormat1.toString()
fastDateFormat1.init()
fastDateFormat2 = FastDateFormat.getDateInstance(3, timeZone0)

# Test 52
# --- translated method: test52 ---
locale0 = Locale.FRANCE
fastDateFormat0 = FastDateFormat.getInstance("", locale0)
linkedList0 = LinkedList()
linkedHashSet0 = LinkedHashSet()
boolean0 = linkedHashSet0.add(locale0)
list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) linkedHashSet0)
simpleTimeZone0 = SimpleTimeZone(0, "")
fastDateFormat1 = FastDateFormat.getDateInstance(1, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))

# Test 28
# --- translated method: test28 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 90
# --- translated method: test90 ---
locale0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(None, JClass("java.util.Locale")))
string0 = ""
timeZone0 = TimeZone.getTimeZone("")
zoneId0 = timeZone0.toZoneId()
boolean0 = timeZone0.observesDaylightTime()
timeZone1 = TimeZone.getTimeZone(zoneId0)
zoneId1 = timeZone1.toZoneId()
fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0, JObject(None, JClass("java.util.Locale")))

# Test 1938
# --- translated method: test1938 ---
timeZone0 = TimeZone.getTimeZone("")
locale0 = None
fastDateFormat0 = FastDateFormat.getDateInstance(1, timeZone0, JObject(None, JClass("java.util.Locale")))

# Test 1510
# --- translated method: test1510 ---
timeZone0 = TimeZone.getDefault()
TimeZone.setDefault(timeZone0)
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0)
fastDateFormat1 = FastDateFormat.getDateInstance(1, timeZone0)

# Test 1785
# --- translated method: test1785 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1158
# --- translated method: test1158 ---
int0 = 0
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1970
# --- translated method: test1970 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1730
# --- translated method: test1730 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 2002
# --- translated method: test2002 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
mockDate0 = Date()
string0 = fastDateFormat0.format(JObject(mockDate0, JClass("java.util.Date")))
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar()
locale0 = Locale.KOREAN
locale1 = locale0.stripExtensions()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3, locale0)
timeZone0 = TimeZone.getTimeZone("Friday, February 14, 2014")
fastDateFormat2 = FastDateFormat.getInstance("", timeZone0)
fastDateFormat3 = FastDateFormat.getDateInstance(3, locale0)

# Test 1856
# --- translated method: test1856 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 1978
# --- translated method: test1978 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1554
# --- translated method: test1554 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1417
# --- translated method: test1417 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1193
# --- translated method: test1193 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 945
# --- translated method: test945 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 50
# --- translated method: test50 ---
fastDateFormat0 = FastDateFormat.getInstance()
fastDateFormat0.init()
locale0 = Locale.JAPAN
fastDateFormat1 = FastDateFormat.getDateInstance(2, locale0)

# Test 26
# --- translated method: test26_dup1 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 2123
# --- translated method: test2123 ---
fastDateFormat0 = FastDateFormat.getDateInstance(1, JObject(None, JClass("java.util.TimeZone")))

# Test 78
# --- translated method: test78_dup1 ---
simpleTimeZone0 = SimpleTimeZone(0, "[Defects4J_BugReport_Violation]")
fastDateFormat0 = FastDateFormat.getDateInstance(0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))

# Test 60
# --- translated method: test60 ---
locale0 = Locale.GERMANY
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 406
# --- translated method: test406 ---
int0 = 1
timeZone0 = None
fastDateFormat0 = FastDateFormat.getDateInstance(1, JObject(None, JClass("java.util.TimeZone")))

# Test 921
# --- translated method: test921 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 612
# --- translated method: test612 ---
int0 = 0
timeZone0 = None
fastDateFormat0 = FastDateFormat.getDateInstance(0, JObject(None, JClass("java.util.TimeZone")))

# Test 847
# --- translated method: test847 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
mockSimpleDateFormat0 = SimpleDateFormat()
locale0 = Locale.CHINESE
dateFormat0 = DateFormat.getDateInstance(1, locale0)

# Test 296
# --- translated method: test296 ---
timeZone0 = None
fastDateFormat0 = FastDateFormat.getDateInstance(0, JObject(None, JClass("java.util.TimeZone")))

# Test 142
# --- translated method: test142 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.CANADA
fastDateFormat0 = FastDateFormat.getDateInstance(1, timeZone0, locale0)

# Test 2346
# --- translated method: test2346 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 3833
# --- translated method: test3833 ---
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 3717
# --- translated method: test3717 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CHINA
fastDateFormat1 = FastDateFormat.getInstance("", locale0)
string0 = "\"6NEo(9"
fastDateFormat2 = FastDateFormat.getDateInstance_original(0)
fastDateFormat3 = FastDateFormat.getDateInstance(3)

# Test 2850
# --- translated method: test2850 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 2817
# --- translated method: test2817 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 3316
# --- translated method: test3316 ---
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 2082
# --- translated method: test2082 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 3663
# --- translated method: test3663 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 1408
# --- translated method: test1408 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 3516
# --- translated method: test3516 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
locale0 = Locale.GERMAN
string0 = locale0.getDisplayCountry()
boolean0 = locale0.hasExtensions()
fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0)

# Test 2811
# --- translated method: test2811 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
locale0 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0)

# Test 2733
# --- translated method: test2733 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 3885
# --- translated method: test3885 ---
locale0 = Locale.GERMAN
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 2884
# --- translated method: test2884 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0, JObject(None, JClass("java.util.Locale")))

# Test 2612
# --- translated method: test2612 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CHINA
fastDateFormat1 = FastDateFormat.getInstance("", locale0)
string0 = "\"6NEo(9"
fastDateFormat2 = FastDateFormat.getDateInstance_original(0)
fastDateFormat3 = FastDateFormat.getDateInstance(3)

# Test 1947
# --- translated method: test1947 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 1820
# --- translated method: test1820 ---
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 415
# --- translated method: test415 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.ITALIAN
fastDateFormat1 = FastDateFormat.getDateInstance(3, locale0)

# Test 308
# --- translated method: test308 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 56
# --- translated method: test56_dup1 ---
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 54
# --- translated method: test54 ---
timeZone0 = TimeZone.getDefault()
fastDateFormat0 = FastDateFormat.getDateInstance(0, timeZone0)

# Test 52
# --- translated method: test52_dup1 ---
locale0 = Locale.ENGLISH
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 2746
# --- translated method: test2746 ---
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

# Test 2359
# --- translated method: test2359 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
locale0 = Locale.ENGLISH
fastDateFormat1 = FastDateFormat.getDateInstance_original(2)
fastDateFormat2 = FastDateFormat.getDateInstance(1)

# Test 1760
# --- translated method: test1760 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)

# Test 1682
# --- translated method: test1682 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)

# Test 2390
# --- translated method: test2390 ---
locale0 = Locale.ENGLISH
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)

# Test 2474
# --- translated method: test2474 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 2229
# --- translated method: test2229 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1738
# --- translated method: test1738 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 2643
# --- translated method: test2643 ---
locale0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 2586
# --- translated method: test2586 ---
locale0 = Locale.ENGLISH
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)

# Test 2331
# --- translated method: test2331 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
locale0 = Locale.ENGLISH
fastDateFormat1 = FastDateFormat.getDateInstance_original(2)
fastDateFormat2 = FastDateFormat.getDateInstance(1)

# Test 2260
# --- translated method: test2260 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 2857
# --- translated method: test2857 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 1662
# --- translated method: test1662 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1483
# --- translated method: test1483 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1469
# --- translated method: test1469 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)

# Test 1468
# --- translated method: test1468 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)

# Test 1018
# --- translated method: test1018 ---
fastDateFormat0 = FastDateFormat.getDateInstance_original(0)
string0 = ""
string1 = ""
simpleTimeZone0 = SimpleTimeZone(0, "")
locale0 = Locale.TAIWAN
fastDateFormat1 = FastDateFormat.getInstance("", JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
locale1 = fastDateFormat0.getLocale()
string2 = locale0.toLanguageTag()
int0 = fastDateFormat1.getMaxLengthEstimate()
fastDateFormat2 = FastDateFormat.getDateTimeInstance_original(1, 1)
zoneOffset0 = ZoneOffset.MIN
zoneId0 = zoneOffset0.normalized()
zoneId1 = zoneId0.normalized()
timeZone0 = TimeZone.getTimeZone(zoneId0)
locale2 = locale1.stripExtensions()
fastDateFormat3 = FastDateFormat.getDateInstance(2, timeZone0, locale2)

# Test 981
# --- translated method: test981 ---
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
string0 = ""
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[4] = 2
intArray0[1] = 1
intArray0[2] = 1
intArray0[4] = 1
fastDateFormat1 = FastDateFormat.getInstance("")
timeZone0 = None
fastDateFormat2 = FastDateFormat.getDateInstance(1, JObject(None, JClass("java.util.TimeZone")))

# Test 978
# --- translated method: test978 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 381
# --- translated method: test381 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 366
# --- translated method: test366 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
string0 = ""
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 2
intArray0[1] = 1
intArray0[2] = 1
intArray0[4] = 1
fastDateFormat1 = FastDateFormat.getInstance("")
fastDateFormat2 = FastDateFormat.getDateInstance(1, JObject(None, JClass("java.util.TimeZone")))

# Test 90
# --- translated method: test90_dup2 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 36
# --- translated method: test36 ---
fastDateFormat0 = FastDateFormat.getDateInstance_original(0)
string0 = ""
string1 = ""
simpleTimeZone0 = SimpleTimeZone(0, "")
locale0 = Locale.TAIWAN
fastDateFormat1 = FastDateFormat.getInstance("", JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
locale1 = fastDateFormat0.getLocale()
string2 = locale0.toLanguageTag()
int0 = fastDateFormat1.getMaxLengthEstimate()
fastDateFormat2 = FastDateFormat.getDateInstance(0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
zoneOffset0 = ZoneOffset.MIN
zoneId0 = zoneOffset0.normalized()
zoneId1 = zoneId0.normalized()
timeZone0 = TimeZone.getTimeZone(zoneId0)
locale2 = locale1.stripExtensions()
fastDateFormat3 = FastDateFormat.getDateInstance(2, timeZone0, locale2)

# Test 6
# --- translated method: test6_dup1 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)

# Test 100
# --- translated method: test100 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 80
# --- translated method: test80 ---
fastDateFormat0 = FastDateFormat.getDateInstance(1)

# Test 22
# --- translated method: test22_dup1 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
timeZone0 = fastDateFormat0.getTimeZone()
fastDateFormat1 = FastDateFormat.getDateInstance(3)

# Test 10
# --- translated method: test10_dup2 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateInstance(0)
