# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_50a\FailingTests.java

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

# Test 100
# --- translated method: test100 ---
int0 = (-1606)
timeZone0 = None
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1606
FastDateFormat.getDateTimeInstance((-1061), (-1606), JObject(None, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 58
# --- translated method: test58 ---
int0 = (-1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1
FastDateFormat.getDateTimeInstance((-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 48
# --- translated method: test48 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.ITALY
mockSimpleDateFormat0 = SimpleDateFormat("", locale0)
timeZone0 = mockSimpleDateFormat0.getTimeZone()
fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0)
fastDateFormat2 = FastDateFormat.getTimeInstance(3, locale0)
locale1 = fastDateFormat0.getLocale()
fastDateFormat3 = FastDateFormat.getDateInstance_original(2)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 122
FastDateFormat.getDateTimeInstance(0, 122)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4
# --- translated method: test4 ---
int0 = (-4167)
timeZone0 = TimeZone.getDefault()
locale0 = Locale("", "")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -4167
FastDateFormat.getDateTimeInstance((-4167), 0, timeZone0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2290
# --- translated method: test2290 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
locale0 = Locale.PRC
fastDateFormat1 = FastDateFormat.getDateInstance(0)
dateFormatSymbols0 = DateFormatSymbols()
mockSimpleDateFormat0 = SimpleDateFormat("yyyy-M-d", dateFormatSymbols0)
timeZone0 = mockSimpleDateFormat0.getTimeZone()
linkedList0 = LinkedList()
locale_FilteringMode0 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES
list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) None, locale_FilteringMode0)
list1 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) list0)
fastDateFormat2 = FastDateFormat.getTimeInstance(2, timeZone0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 31
FastDateFormat.getDateTimeInstance(31, 3, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1152
# --- translated method: test1152 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
parsePosition0 = ParsePosition(2)
object0 = fastDateFormat0.parseObject("", parsePosition0)
parsePosition1 = ParsePosition(1)
parsePosition1.setIndex(3)
object1 = fastDateFormat0.parseObject("/J$D?Wrw6m8q", parsePosition1)
list0 = fastDateFormat0.parsePattern()
string0 = fastDateFormat0.getPattern()
simpleTimeZone0 = SimpleTimeZone(0, "1OP")
locale0 = Locale.ENGLISH
fastDateFormat1 = FastDateFormat.getTimeInstance(1, locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 106
FastDateFormat.getDateTimeInstance(6, 106, JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 881
# --- translated method: test881 ---
timeZone0 = TimeZone.getDefault()
int0 = 0
string0 = timeZone0.getDisplayName(False, 0)
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0)
timeZone1 = fastDateFormat0.getTimeZone()
locale1 = fastDateFormat0.getLocale()
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat1 = FastDateFormat.getDateInstance_original(0)
mockGregorianCalendar0 = GregorianCalendar(timeZone0)
locale2 = Locale.PRC
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 366
FastDateFormat.getDateTimeInstance(366, 1, timeZone1, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1561
# --- translated method: test1561 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.ITALIAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 2130
FastDateFormat.getDateTimeInstance(1267, 2130, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 918
# --- translated method: test918 ---
int0 = (-425)
dateFormatSymbols0 = DateFormatSymbols()
mockSimpleDateFormat0 = SimpleDateFormat("", dateFormatSymbols0)
timeZone0 = mockSimpleDateFormat0.getTimeZone()
locale0 = Locale.PRC
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -425
FastDateFormat.getDateTimeInstance((-425), (-425), timeZone0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2375
# --- translated method: test2375 ---
dateFormatSymbols0 = DateFormatSymbols()
mockSimpleDateFormat0 = SimpleDateFormat("", dateFormatSymbols0)
timeZone0 = mockSimpleDateFormat0.getTimeZone()
locale0 = Locale.PRC
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -425
FastDateFormat.getDateTimeInstance((-425), (-425), timeZone0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2010
# --- translated method: test2010 ---
decimalFormat0 = DecimalFormat()
locale0 = Locale.PRC
string0 = locale0.getDisplayCountry(locale0)
string1 = locale0.getDisplayVariant(locale0)
locale1 = Locale.KOREAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 96
FastDateFormat.getDateTimeInstance(5, 96)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2026
# --- translated method: test2026 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)
locale1 = Locale.JAPAN
string0 = locale1.getDisplayVariant(locale0)
locale2 = Locale.ROOT
fastDateFormat3 = FastDateFormat.getDateInstance_original(0)
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat4 = FastDateFormat.getDateTimeInstance_original(0, 0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 105
FastDateFormat.getDateTimeInstance(1, 105)
} catch(Throwable t) {
verifyOracleException(t)

# Test 929
# --- translated method: test929 ---
fastDateFormat0 = FastDateFormat.getTimeInstance(0)
decimalFormat0 = DecimalFormat()
locale0 = Locale.PRC
locale1 = Locale("")
string0 = locale0.getDisplayCountry(locale1)
string1 = locale1.getDisplayVariant(locale0)
locale2 = Locale.ROOT
fastDateFormat1 = FastDateFormat.getTimeInstance(3, locale2)
int0 = 0
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat2 = FastDateFormat.getDateTimeInstance_original(2, 3)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 96
FastDateFormat.getDateTimeInstance(5, 96)
} catch(Throwable t) {
verifyOracleException(t)

# Test 48
# --- translated method: test48_dup1 ---
locale0 = Locale.ITALIAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1840
FastDateFormat.getDateTimeInstance(0, (-1840), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 58
# --- translated method: test58_dup1 ---
int0 = (-1651)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1651
FastDateFormat.getDateTimeInstance((-1651), 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 38
# --- translated method: test38 ---
int0 = 1524
locale0 = Locale.CHINA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1524
FastDateFormat.getDateTimeInstance(1, 1524, locale0)
} catch(Throwable t) {
verifyOracleException(t)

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
fastDateFormat2 = FastDateFormat.getTimeInstance(0)
fastDateFormat3 = FastDateFormat.getInstance()
zoneId2 = timeZone1.toZoneId()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 2968
FastDateFormat.getDateTimeInstance(2, 2968, timeZone1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2
# --- translated method: test2 ---
int0 = (-43)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -43
FastDateFormat.getDateTimeInstance((-43), (-43))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1697
# --- translated method: test1697 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
mockDate0 = Date()
string0 = fastDateFormat0.format(JObject(mockDate0, JClass("java.util.Date")))
fastDateFormat1 = FastDateFormat.getInstance("h:mm:ss a z", locale0)
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar()
locale1 = Locale.KOREAN
locale2 = Locale.US
locale3 = locale2.stripExtensions()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 355
FastDateFormat.getDateTimeInstance(97, 355, locale1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1679
# --- translated method: test1679 ---
simpleTimeZone0 = SimpleTimeZone(0, "pl)lr}$")
locale0 = Locale.TAIWAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 95
FastDateFormat.getDateTimeInstance(2, 95)

# Test 1785
# --- translated method: test1785 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
int0 = 964
string1 = "o=6"
int1 = 10
int2 = (-1)
int3 = (-4424)
int4 = 2059
simpleTimeZone0 = SimpleTimeZone(964, "org.apache.commons.lang.time.FastDateFormat$TwoDigitYearField")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 113
FastDateFormat.getDateTimeInstance((-806), 113, JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1710
# --- translated method: test1710 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
simpleTimeZone0 = SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 109
FastDateFormat.getDateTimeInstance(1, 109, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1239
# --- translated method: test1239 ---
timeZone0 = TimeZone.getDefault()
TimeZone.setDefault(timeZone0)
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0, timeZone0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -831
FastDateFormat.getDateTimeInstance((-831), 0, timeZone0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1730
# --- translated method: test1730 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
mockDate0 = Date()
string0 = fastDateFormat0.format(JObject(mockDate0, JClass("java.util.Date")))
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar()
locale0 = Locale.KOREAN
fastDateFormat1 = FastDateFormat.getTimeInstance(0, JObject(None, JClass("java.util.TimeZone")), locale0)
locale1 = Locale("$qV", "yyyy'\uB144' M'\uC6D4' d'\uC77C' '('EE')' a h'\uC2DC' mm'\uBD84' ss'\uCD08' z", "defects4j.instrumentation.enabled")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 5
FastDateFormat.getDateTimeInstance(5, 0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1118
# --- translated method: test1118 ---
timeZone0 = TimeZone.getDefault()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -5
FastDateFormat.getDateTimeInstance(0, (-5))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1930
# --- translated method: test1930 ---
int0 = 0
locale0 = Locale.FRENCH
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
int1 = 90
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 90
FastDateFormat.getDateTimeInstance(1, 90)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1978
# --- translated method: test1978 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
string1 = fastDateFormat1.format(JLong(5))
simpleTimeZone0 = SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]")
timeZone0 = TimeZone.getDefault()
string2 = "St4xhw6/["
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 13
FastDateFormat.getDateTimeInstance(2, 13)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1616
# --- translated method: test1616 ---
int0 = (-1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateTimeInstance((-1), 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1417
# --- translated method: test1417 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
string1 = fastDateFormat1.format(JLong(5))
simpleTimeZone0 = SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]")
timeZone0 = TimeZone.getDefault()
TimeZone.setDefault(simpleTimeZone0)
string2 = "St4xhw6/["
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 13
FastDateFormat.getDateTimeInstance(2, 13)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1193
# --- translated method: test1193 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
simpleTimeZone0 = SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 109
FastDateFormat.getDateTimeInstance(1, 109, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 945
# --- translated method: test945 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
simpleTimeZone0 = SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1
FastDateFormat.getDateTimeInstance(1, (-1), JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 921
# --- translated method: test921 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getTimeInstance(1, locale0)
simpleTimeZone0 = SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1
FastDateFormat.getDateTimeInstance(1, (-1), JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 669
# --- translated method: test669 ---
fastDateFormat0 = FastDateFormat.getInstance("")
list0 = fastDateFormat0.parsePattern()
fastDateFormat1 = FastDateFormat.getInstance()
simpleTimeZone0 = SimpleTimeZone(3, "R.2QI6kC'e$N\"u")
locale0 = Locale.TAIWAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateTimeInstance((-1), 3, JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 556
# --- translated method: test556 ---
int0 = 1417
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1417
FastDateFormat.getDateTimeInstance(1417, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 515
# --- translated method: test515 ---
string0 = ",otm0>y"
int0 = (-2531)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -2531
FastDateFormat.getDateTimeInstance(0, (-2531))
} catch(Throwable t) {
verifyOracleException(t)

# Test 82
# --- translated method: test82 ---
int0 = (-459)
string0 = "wNp:Q"
simpleTimeZone0 = SimpleTimeZone((-459), "wNp:Q")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -459
FastDateFormat.getDateTimeInstance((-459), (-459), JObject(simpleTimeZone0, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 62
# --- translated method: test62 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1
FastDateFormat.getDateTimeInstance(63, (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1314
# --- translated method: test1314 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1564
FastDateFormat.getDateTimeInstance((-1), (-1564))
} catch(Throwable t) {
verifyOracleException(t)

# Test 30
# --- translated method: test30_dup1 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 122
FastDateFormat.getDateTimeInstance(0, 122, JObject(None, JClass("java.util.Locale")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
locale0 = new Locale("w", "(3u,KS-<q", "O_i?dC-ws")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 4
FastDateFormat.getDateTimeInstance(4, 4, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4
# --- translated method: test4_dup1 ---
locale0 = Locale.KOREAN
linkedList0 = LinkedList()
linkedList1 = LinkedList()
set0 = ZoneId.getAvailableZoneIds()
locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING
list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList1, (Collection<String>) set0, locale_FilteringMode0)
list1 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) list0, locale_FilteringMode0)
list2 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) list1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 2715
FastDateFormat.getDateTimeInstance(2715, 2715, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4104
# --- translated method: test4104 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 82
FastDateFormat.getDateTimeInstance(578, 82)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3766
# --- translated method: test3766 ---
int0 = 45
locale0 = Locale.JAPANESE
string0 = locale0.getDisplayLanguage()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 31
FastDateFormat.getDateTimeInstance(45, 31, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3926
# --- translated method: test3926 ---
int0 = 0
locale0 = Locale.JAPANESE
string0 = locale0.getDisplayLanguage()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 45
FastDateFormat.getDateTimeInstance(45, 0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1294
# --- translated method: test1294 ---
locale0 = Locale("org.apache.commons.lang.tie.FastDateFormat$TwentyFourHourField", "org.apache.commons.lang.tie.FastDateFormat$TwentyFourHourField")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -279
FastDateFormat.getDateTimeInstance((-332), (-279), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3858
# --- translated method: test3858 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(1, 1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 578
FastDateFormat.getDateTimeInstance(1, 578)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1691
# --- translated method: test1691 ---
int0 = 45
int1 = 31
locale0 = Locale.JAPANESE
string0 = locale0.getDisplayLanguage()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 31
FastDateFormat.getDateTimeInstance(45, 31, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2123
# --- translated method: test2123 ---
fastDateFormat0 = FastDateFormat.getDateInstance(1, JObject(None, JClass("java.util.TimeZone")))
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 8
FastDateFormat.getDateTimeInstance(0, 8)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1100
# --- translated method: test1100 ---
parsePosition0 = ParsePosition((-1294))
locale0 = Locale.ROOT
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1294
FastDateFormat.getDateTimeInstance((-1294), (-1294))
} catch(Throwable t) {
verifyOracleException(t)

# Test 453
# --- translated method: test453 ---
int0 = 45
int1 = 0
locale0 = Locale.JAPANESE
string0 = locale0.getDisplayLanguage()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 45
FastDateFormat.getDateTimeInstance(45, 0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24_dup1 ---
int0 = 45
locale0 = Locale.JAPANESE
string0 = locale0.getDisplayLanguage()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 45
FastDateFormat.getDateTimeInstance(45, 0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 14
# --- translated method: test14_dup1 ---
int0 = 48
simpleTimeZone0 = SimpleTimeZone((-1832), "org.apache.commons.lang.time.FastDateFormat$UnpaddedNumberField")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 48
FastDateFormat.getDateTimeInstance(1, 48, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4
# --- translated method: test4_dup2 ---
zoneOffset0 = ZoneOffset.MAX
timeZone0 = TimeZone.getTimeZone(JObject(zoneOffset0, JClass("java.time.ZoneId")))
locale0 = Locale("", "")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1294
FastDateFormat.getDateTimeInstance((-1294), (-1294), timeZone0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 225
# --- translated method: test225 ---
locale0 = Locale.FRENCH
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 6
FastDateFormat.getDateTimeInstance(6, 1, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2404
# --- translated method: test2404 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -525
FastDateFormat.getDateTimeInstance((-525), (-525))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4304
# --- translated method: test4304 ---
timeZone0 = TimeZone.getTimeZone("dtdMr")
locale0 = Locale.CHINA
string0 = locale0.getDisplayScript(locale0)
simpleTimeZone0 = SimpleTimeZone(216, ">sX]G?3|A`D3jS= @8")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2099
FastDateFormat.getDateTimeInstance(2099, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3866
# --- translated method: test3866 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 97
FastDateFormat.getDateTimeInstance(97, 3)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4387
# --- translated method: test4387 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 573
FastDateFormat.getDateTimeInstance(2, 573)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3267
# --- translated method: test3267 ---
fastDateFormat0 = FastDateFormat.getInstance()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 1)
locale0 = Locale.UK
locale1 = Locale.TRADITIONAL_CHINESE
string0 = locale1.getDisplayName()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 83
FastDateFormat.getDateTimeInstance(90, 83, locale1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4079
# --- translated method: test4079 ---
locale0 = Locale.KOREA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 77
FastDateFormat.getDateTimeInstance(77, 77)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4921
# --- translated method: test4921 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CANADA_FRENCH
locale1 = Locale.CANADA_FRENCH
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 95
FastDateFormat.getDateTimeInstance(95, 1, locale1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4877
# --- translated method: test4877 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CANADA
locale1 = Locale.CANADA_FRENCH
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 95
FastDateFormat.getDateTimeInstance(95, 1, locale1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3760
# --- translated method: test3760 ---
locale0 = Locale.CANADA
set0 = locale0.getExtensionKeys()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 39
FastDateFormat.getDateTimeInstance(39, 39, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4008
# --- translated method: test4008 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 2766
FastDateFormat.getDateTimeInstance(114, 2766)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1792
# --- translated method: test1792 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
locale0 = Locale.UK
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1889
FastDateFormat.getDateTimeInstance(0, 1889, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1043
# --- translated method: test1043 ---
timeZone0 = TimeZone.getTimeZone("dtdMr")
locale0 = Locale.CHINA
string0 = locale0.getDisplayScript(locale0)
simpleTimeZone0 = SimpleTimeZone(216, ">sX]G?3|A`D3jS= @8")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2099
FastDateFormat.getDateTimeInstance(2099, 1, JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 723
# --- translated method: test723 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
locale0 = Locale.UK
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1889
FastDateFormat.getDateTimeInstance(50, 1889, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 493
# --- translated method: test493 ---
fastDateFormat0 = FastDateFormat.getInstance("")
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
simpleTimeZone0 = SimpleTimeZone(2, "")
simpleTimeZone0.setEndRule(81, 0, 0, 112, True)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 112
FastDateFormat.getDateTimeInstance(112, 3, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 30
# --- translated method: test30_dup2 ---
int0 = 369
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -109
FastDateFormat.getDateTimeInstance(369, (-109))
} catch(Throwable t) {
verifyOracleException(t)

# Test 22
# --- translated method: test22 ---
int0 = (-3)
locale0 = Locale.GERMAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -2144
FastDateFormat.getDateTimeInstance((-3), (-2144), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 32
# --- translated method: test32 ---
locale0 = Locale.UK
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1218
FastDateFormat.getDateTimeInstance((-151), 1218, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 396
# --- translated method: test396 ---
int0 = 796
string0 = "[Defects4J_BugReport_Violation]"
timeZone0 = TimeZone.getTimeZone("[Defects4J_BugReport_Violation]")
string1 = ""
timeZone0.setID("")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 796
FastDateFormat.getDateTimeInstance(796, 796, timeZone0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 152
# --- translated method: test152 ---
mockSimpleDateFormat0 = SimpleDateFormat()
timeZone0 = mockSimpleDateFormat0.getTimeZone()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -73
FastDateFormat.getDateTimeInstance(0, (-73), timeZone0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 238
# --- translated method: test238 ---
int0 = 1
locale0 = Locale.US
object0 = locale0.clone()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 100
FastDateFormat.getDateTimeInstance(100, 100, JObject(None, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 88
# --- translated method: test88_dup1 ---
int0 = 4244
int1 = 933
locale0 = Locale.TAIWAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 933
FastDateFormat.getDateTimeInstance(4244, 933, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1425
FastDateFormat.getDateTimeInstance((-1425), (-1425))
} catch(Throwable t) {
verifyOracleException(t)

# Test 28
# --- translated method: test28_dup1 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -767
FastDateFormat.getDateTimeInstance((-767), (-767), JObject(None, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 8
# --- translated method: test8 ---
int0 = 189
timeZone0 = None
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 189
FastDateFormat.getDateTimeInstance(189, 189, JObject(None, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 98
# --- translated method: test98 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -4994
FastDateFormat.getDateTimeInstance((-4994), 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 86
# --- translated method: test86 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1642
FastDateFormat.getDateTimeInstance(0, 1642)
} catch(Throwable t) {
verifyOracleException(t)

# Test 647
# --- translated method: test647_dup1 ---
int0 = 841
int1 = 1006
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1006
FastDateFormat.getDateTimeInstance(841, 1006)
} catch(Throwable t) {
verifyOracleException(t)

# Test 92
# --- translated method: test92_dup1 ---
int0 = 841
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1006
FastDateFormat.getDateTimeInstance(841, 1006)
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
int0 = 60
locale0 = Locale.GERMAN
locale1 = Locale.FRANCE
string0 = locale0.getDisplayCountry(locale1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 8
FastDateFormat.getDateTimeInstance(60, 8, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1135
# --- translated method: test1135 ---
int0 = 1642
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1642
FastDateFormat.getDateTimeInstance(0, 1642)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1107
# --- translated method: test1107 ---
int0 = 2078
int1 = 0
timeZone0 = TimeZone.getDefault()
timeZone1 = TimeZone.getDefault()
locale0 = Locale.CHINA
string0 = timeZone0.getDisplayName(locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2078
FastDateFormat.getDateTimeInstance(2078, 0, timeZone0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 521
# --- translated method: test521 ---
simpleTimeZone0 = SimpleTimeZone(705, "&EK?pZ 2")
simpleTimeZone0.setRawOffset(705)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 705
FastDateFormat.getDateTimeInstance((-1), 705, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1153
# --- translated method: test1153 ---
int0 = 0
int1 = 8
locale0 = Locale.GERMAN
locale1 = Locale.FRANCE
string0 = locale1.getDisplayCountry(locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 8
FastDateFormat.getDateTimeInstance(0, 8, locale1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1122
# --- translated method: test1122 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
string0 = None
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -2515
FastDateFormat.getDateTimeInstance(0, (-2515))
} catch(Throwable t) {
verifyOracleException(t)

# Test 351
# --- translated method: test351 ---
int0 = 0
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 31
FastDateFormat.getDateTimeInstance(31, 0, JObject(None, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 226
# --- translated method: test226 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
string0 = None
int0 = 2263
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -2515
FastDateFormat.getDateTimeInstance(0, (-2515))
} catch(Throwable t) {
verifyOracleException(t)

# Test 88
# --- translated method: test88_dup2 ---
locale0 = Locale.forLanguageTag("{m? .9-84uw")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1636
FastDateFormat.getDateInstance(1636, locale0)

# Test 56
# --- translated method: test56 ---
fastDateFormat0 = FastDateFormat.getDateInstance_original(0)
long0 = JLong(0)
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = JDouble(JLong(0))
doubleArray0[1] = 3220.22720231372
doubleArray0[2] = 984.2099184
doubleArray0[3] = JDouble(1)
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = "org.apache.commons.lang.time.FastDateFormat$TimeZoneNameRule"
stringArray0[2] = "ea*H!CsCFHlOZ"
stringArray0[3] = ""
stringArray0[4] = "org.apache.commons.lang.time.FastDateFormat$TextField"
stringArray0[5] = ""
string0 = "vi|7?;EnBk"
stringArray0[6] = "vi|7?;EnBk"
stringArray0[7] = "hL6*VF+@LvL"
stringArray0[8] = "_:NkS?p"
choiceFormat0 = None
choiceFormat0 = ChoiceFormat(doubleArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 26
# --- translated method: test26 ---
timeZone0 = None
locale0 = Locale.FRENCH
fastDateFormat0 = FastDateFormat.getTimeInstance(0, JObject(None, JClass("java.util.TimeZone")), locale0)
string0 = "h:2U'6FDn"
mockSimpleDateFormat0 = None
mockSimpleDateFormat0 = SimpleDateFormat("h:2U'6FDn")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1376
FastDateFormat.getDateTimeInstance_original(3182, 1376)
} catch(Throwable t) {
verifyOracleException(t)

# Test 12
# --- translated method: test12 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
int0 = 0
int1 = 0
string0 = ""
int2 = 1
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(0, "", 563, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 706
# --- translated method: test706 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 31
FastDateFormat.getDateTimeInstance(0, 31)
} catch(Throwable t) {
verifyOracleException(t)

# Test 8
# --- translated method: test8 ---
int0 = 31
locale0 = Locale.forLanguageTag("4*2")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 31
FastDateFormat.getDateTimeInstance(31, 31, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0, JObject(None, JClass("java.util.TimeZone")))
locale0 = Locale.CHINA
fastDateFormat1 = FastDateFormat.getTimeInstance(0, JObject(None, JClass("java.util.TimeZone")), locale0)
parsePosition0 = ParsePosition(0)
object0 = fastDateFormat1.parseObject("org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField", parsePosition0)
fastDateFormat0.init()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 214
FastDateFormat.getDateInstance(214)

# Test 90
# --- translated method: test90 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1279
FastDateFormat.getDateInstance(1279, JObject(None, JClass("java.util.Locale")))

# Test 2
# --- translated method: test2 ---
int0 = 0
timeZone0 = TimeZone.getDefault()
timeZone1 = TimeZone.getDefault()
locale0 = Locale.CHINA
string0 = timeZone0.getDisplayName(locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2078
FastDateFormat.getDateTimeInstance(2078, 0, timeZone0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 96
# --- translated method: test96 ---
timeZone0 = TimeZone.getDefault()
zoneId0 = timeZone0.toZoneId()
timeZone1 = TimeZone.getTimeZone(zoneId0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1594
FastDateFormat.getDateTimeInstance((-4350), 1594, timeZone1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 706
# --- translated method: test706 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 31
FastDateFormat.getDateTimeInstance(0, 31)
} catch(Throwable t) {
verifyOracleException(t)

# Test 8
# --- translated method: test8_dup1 ---
int0 = 31
locale0 = Locale.forLanguageTag("4*2")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 31
FastDateFormat.getDateTimeInstance(31, 31, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2
# --- translated method: test2_dup1 ---
int0 = 0
timeZone0 = TimeZone.getDefault()
timeZone1 = TimeZone.getDefault()
locale0 = Locale.CHINA
string0 = timeZone0.getDisplayName(locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2078
FastDateFormat.getDateTimeInstance(2078, 0, timeZone0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 96
# --- translated method: test96 ---
timeZone0 = TimeZone.getDefault()
zoneId0 = timeZone0.toZoneId()
timeZone1 = TimeZone.getTimeZone(zoneId0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1594
FastDateFormat.getDateTimeInstance((-4350), 1594, timeZone1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2346
# --- translated method: test2346 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1
FastDateFormat.getDateTimeInstance(3, (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3833
# --- translated method: test3833 ---
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
fieldPosition0 = FieldPosition(72)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3, locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -23
FastDateFormat.getDateTimeInstance((-23), 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2850
# --- translated method: test2850 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
int0 = 723
string0 = "w yJ JPI^e$b2!"
int1 = 3600000
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 3600000
FastDateFormat.getDateTimeInstance(0, 3600000)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2817
# --- translated method: test2817 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
string0 = "w yJ JPI^e$b2!"
int0 = 3600000
set0 = locale0.getUnicodeLocaleAttributes()
int1 = fastDateFormat0.hashCode()
mockGregorianCalendar0 = GregorianCalendar(0, 3, 5789, 5789, 0)
date0 = mockGregorianCalendar0.getGregorianChange()
fieldPosition0 = FieldPosition(JObject(None, JClass("Field")))
stringBuffer1 = fastDateFormat0.format(JObject(date0, JClass("java.lang.Object")), stringBuffer0, fieldPosition0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 3600000
FastDateFormat.getDateTimeInstance(0, 3600000)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3826
# --- translated method: test3826 ---
locale0 = Locale.KOREA
linkedList0 = LinkedList()
locale1 = Locale.UK
set0 = locale1.getUnicodeLocaleAttributes()
locale_FilteringMode0 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES
list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0, locale_FilteringMode0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 90
FastDateFormat.getDateTimeInstance(90, 0, locale1)
} catch(Throwable t) {
verifyOracleException(t)
