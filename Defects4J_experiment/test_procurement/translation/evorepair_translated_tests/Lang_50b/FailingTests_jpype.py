# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_50b\FailingTests.java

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

# Test 78
# --- translated method: test78 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 48
FastDateFormat.getDateInstance(48)

# Test 20
# --- translated method: test20 ---
fastDateFormat0 = FastDateFormat.getInstance()
fastDateFormat1 = FastDateFormat.getDateInstance_original(3)
timeZone0 = None
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES
list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) linkedList1, locale_FilteringMode0)
locale0 = Locale.lookup(linkedList0, list0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 41
FastDateFormat.getDateInstance(41, JObject(None, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))

# Test 8
# --- translated method: test8 ---
fastDateFormat0 = FastDateFormat.getInstance()
timeZone0 = fastDateFormat0.getTimeZone()
string0 = fastDateFormat0.toString()
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.lookup(linkedList0, linkedList1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1745
FastDateFormat.getDateInstance(1745, JObject(None, JClass("java.util.Locale")))

# Test 2
# --- translated method: test2 ---
locale0 = Locale.CHINESE
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -620
FastDateFormat.getDateInstance((-620), locale0)

# Test 1924
# --- translated method: test1924 ---
locale0 = Locale.JAPANESE
locale1 = Locale.forLanguageTag("defects4j.instrumentation.enabled")
string0 = locale1.getDisplayVariant(locale0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
boolean0 = linkedList1.add(locale1)
locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING
list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) linkedList1, locale_FilteringMode0)
list1 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) list0)
list2 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) list1)
locale2 = Locale.lookup(linkedList0, list2)
locale3 = Locale.PRC
string1 = locale3.getDisplayCountry(locale1)
string2 = locale0.getDisplayVariant(locale3)
fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0)
fastDateFormat1 = FastDateFormat.getTimeInstance(1, locale0)
boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2546
FastDateFormat.getDateInstance((-2546))

# Test 2204
# --- translated method: test2204 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)
boolean0 = fastDateFormat2.getTimeZoneOverridesCalendar()
fastDateFormat3 = FastDateFormat.getDateInstance_original(3)
zoneOffset0 = ZoneOffset.MIN
timeZone0 = TimeZone.getTimeZone(JObject(zoneOffset0, JClass("java.time.ZoneId")))
mockGregorianCalendar0 = GregorianCalendar(timeZone0)
timeZone1 = TimeZone.getDefault()
locale1 = Locale.JAPANESE
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 252
FastDateFormat.getDateInstance(252, timeZone0, locale1)

# Test 2124
# --- translated method: test2124 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateInstance(0)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
mockSimpleDateFormat0 = SimpleDateFormat()
timeZone0 = mockSimpleDateFormat0.getTimeZone()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -521
FastDateFormat.getDateInstance((-521), timeZone0)

# Test 636
# --- translated method: test636 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -890
FastDateFormat.getDateInstance((-890))

# Test 2344
# --- translated method: test2344 ---
locale0 = Locale.ITALIAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
object0 = fastDateFormat0.clone()
simpleTimeZone0 = SimpleTimeZone(108, "_mhx?qV$")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2256
FastDateFormat.getDateInstance((-2256), JObject(simpleTimeZone0, JClass("java.util.TimeZone")))

# Test 1362
# --- translated method: test1362 ---
locale0 = Locale.KOREA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -9
FastDateFormat.getDateInstance((-9), locale0)

# Test 1191
# --- translated method: test1191 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -15
FastDateFormat.getDateInstance((-15))

# Test 603
# --- translated method: test603 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -954
FastDateFormat.getDateInstance((-954))

# Test 1467
# --- translated method: test1467 ---
int0 = (-890)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -890
FastDateFormat.getDateInstance((-890))

# Test 40
# --- translated method: test40 ---
int0 = (-954)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -954
FastDateFormat.getDateInstance((-954))

# Test 84
# --- translated method: test84 ---
int0 = 2505
locale0 = Locale.KOREAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2505
FastDateFormat.getDateInstance(2505, locale0)

# Test 62
# --- translated method: test62_dup1 ---
string0 = ""
timeZone0 = TimeZone.getTimeZone("")
string1 = timeZone0.getDisplayName()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 680
FastDateFormat.getDateInstance(680, timeZone0)

# Test 16
# --- translated method: test16 ---
int0 = (-889)
timeZone0 = TimeZone.getDefault()
locale0 = Locale.GERMAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -889
FastDateFormat.getDateInstance((-889), timeZone0, locale0)

# Test 14
# --- translated method: test14 ---
int0 = (-366)
locale0 = Locale.JAPANESE
locale1 = Locale.ITALIAN
string0 = locale0.getDisplayName(locale1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -366
FastDateFormat.getDateInstance((-366), locale0)

# Test 1021
# --- translated method: test1021 ---
locale0 = None
timeZone0 = None
string0 = "{qlNW}"
locale1 = Locale("{qlNW}", "{qlNW}")
stringArray0 = Locale.getISOLanguages()
locale2 = locale1.stripExtensions()
string1 = locale2.getExtension('h')
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 91
FastDateFormat.getDateInstance(91, JObject(None, JClass("java.util.TimeZone")), locale2)

# Test 92
# --- translated method: test92 ---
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
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 5567
FastDateFormat.getDateInstance(5567, locale0)

# Test 76
# --- translated method: test76 ---
timeZone0 = TimeZone.getDefault()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -429
FastDateFormat.getDateInstance((-429), timeZone0)

# Test 42
# --- translated method: test42 ---
locale0 = Locale.FRANCE
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2648
FastDateFormat.getDateInstance(2648, locale0)

# Test 12
# --- translated method: test12 ---
timeZone0 = None
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1353
FastDateFormat.getDateInstance(1353, JObject(None, JClass("java.util.TimeZone")))

# Test 56
# --- translated method: test56 ---
int0 = (-3715)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -3715
FastDateFormat.getDateInstance((-3715))

# Test 24
# --- translated method: test24 ---
int0 = (-228)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -228
FastDateFormat.getDateInstance((-228))

# Test 2
# --- translated method: test2_dup1 ---
int0 = 456
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 456
FastDateFormat.getDateInstance(456)

# Test 3010
# --- translated method: test3010 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2)
locale0 = Locale.ENGLISH
string0 = locale0.getDisplayLanguage()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0)
parsePosition0 = ParsePosition(0)
object0 = fastDateFormat1.clone()
string1 = "d MMM yyyy HH:mm:ss"
simpleTimeZone0 = SimpleTimeZone(0, "d MMM yyyy HH:mm:ss")
string2 = "g^su+tlP|6GI"
int0 = 901
simpleTimeZone1 = SimpleTimeZone(94, "English")
string3 = ""
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -346
FastDateFormat.getDateInstance((-346))

# Test 2337
# --- translated method: test2337 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2)
locale0 = Locale.ENGLISH
string0 = locale0.getDisplayLanguage()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0)
parsePosition0 = ParsePosition(0)
object0 = fastDateFormat0.parseObject("English", parsePosition0)
string1 = "g^su+tlP|6GI"
string2 = "d MMM yyyy HH:mm:ss"
simpleTimeZone0 = SimpleTimeZone(0, "d MMM yyyy HH:mm:ss")
string3 = "M#6"
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1586
FastDateFormat.getDateInstance((-1586))

# Test 2950
# --- translated method: test2950 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2)
locale0 = Locale.ENGLISH
string0 = locale0.getDisplayLanguage()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0)
parsePosition0 = ParsePosition(0)
object0 = fastDateFormat0.parseObject("English", parsePosition0)
string1 = "g^su+tlP|6GI"
simpleTimeZone0 = SimpleTimeZone(0, "d MMM yyyy HH:mm:ss")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1586
FastDateFormat.getDateInstance((-1586))

# Test 3361
# --- translated method: test3361 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2)
locale0 = Locale.ENGLISH
string0 = locale0.getDisplayLanguage()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0)
parsePosition0 = ParsePosition(0)
object0 = fastDateFormat1.clone()
string1 = "g^su+tlP|6GI"
string2 = "d MMM yyyy HH:mm:ss"
simpleTimeZone0 = SimpleTimeZone(0, "d MMM yyyy HH:mm:ss")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1586
FastDateFormat.getDateInstance((-1586))

# Test 4331
# --- translated method: test4331 ---
locale0 = Locale.CHINA
stringWriter0 = StringWriter()
stringBuffer0 = stringWriter0.getBuffer()
stringBuffer1 = stringBuffer0.append(JLong(948))
stringBuffer2 = stringBuffer0.append('9')
int0 = 0
mockGregorianCalendar0 = GregorianCalendar(0, (-469), (-1), 0, 8)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateInstance((-1))

# Test 1752
# --- translated method: test1752 ---
locale0 = Locale.CHINA
stringWriter0 = StringWriter()
stringBuffer0 = stringWriter0.getBuffer()
stringBuffer1 = stringBuffer0.append('9')
int0 = 0
int1 = (-1)
mockGregorianCalendar0 = GregorianCalendar(0, (-455), (-1), 0, 8)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateInstance((-1))

# Test 3560
# --- translated method: test3560 ---
locale0 = Locale.CHINA
stringWriter0 = StringWriter()
stringBuffer0 = stringWriter0.getBuffer()
stringBuffer1 = stringBuffer0.append('9')
int0 = 0
timeZone0 = TimeZone.getTimeZone("sLI4-\"520'Q-,|x=|")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2602
FastDateFormat.getDateInstance(2602, timeZone0, locale0)

# Test 3182
# --- translated method: test3182 ---
locale0 = Locale.US
string0 = locale0.getDisplayCountry()
locale1 = Locale.ROOT
string1 = locale0.getDisplayCountry(locale1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 3179
FastDateFormat.getDateInstance(3179, locale0)

# Test 4145
# --- translated method: test4145 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -553
FastDateFormat.getDateInstance((-553))

# Test 4265
# --- translated method: test4265 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2)
locale0 = Locale.ENGLISH
string0 = locale0.getDisplayLanguage()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0)
object0 = fastDateFormat1.clone()
string1 = "d MMM yyyy HH:mm:ss"
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1586
FastDateFormat.getDateInstance((-1586))

# Test 3102
# --- translated method: test3102 ---
locale0 = Locale.US
string0 = locale0.getDisplayCountry()
locale1 = Locale.ROOT
string1 = locale0.getDisplayCountry(locale1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2337
FastDateFormat.getDateInstance((-2337), locale0)

# Test 4311
# --- translated method: test4311 ---
locale0 = Locale.CHINA
stringWriter0 = StringWriter()
Locale.setDefault(locale0)
stringBuffer0 = stringWriter0.getBuffer()
stringBuffer1 = stringBuffer0.append('9')
mockGregorianCalendar0 = GregorianCalendar(0, (-455), (-1), 0, 8)
locale1 = Locale.US
fastDateFormat0 = FastDateFormat.getInstance("yyyy'\u5E74'M'\u6708'd'\u65E5' EEEE ah:mm", locale1)
list0 = fastDateFormat0.parsePattern()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateInstance((-1))

# Test 2204
# --- translated method: test2204_dup1 ---
mockSimpleDateFormat0 = SimpleDateFormat()
locale0 = Locale.FRENCH
locale1 = Locale.TRADITIONAL_CHINESE
fastDateFormat0 = FastDateFormat.getInstance()
simpleTimeZone0 = SimpleTimeZone(1239, "KBR4B4gEOarcH! ")
locale2 = Locale.FRENCH
string0 = locale1.getDisplayName()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 122
FastDateFormat.getDateInstance(122, JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale2)

# Test 1776
# --- translated method: test1776 ---
int0 = (-1832)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1832
FastDateFormat.getDateInstance((-1832))

# Test 902
# --- translated method: test902 ---
zoneOffset0 = ZoneOffset.MAX
timeZone0 = TimeZone.getTimeZone(JObject(zoneOffset0, JClass("java.time.ZoneId")))
zoneOffset1 = ZoneOffset.MAX
zoneOffset2 = ZoneOffset.MAX
zoneRules0 = zoneOffset2.getRules()
zoneRules1 = zoneOffset2.getRules()
timeZone1 = TimeZone.getTimeZone(JObject(zoneOffset1, JClass("java.time.ZoneId")))
locale0 = Locale.CHINA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 92
FastDateFormat.getDateInstance(92, timeZone1, locale0)

# Test 46
# --- translated method: test46 ---
int0 = (-1)
locale0 = Locale.CHINESE
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateInstance((-1), locale0)

# Test 10
# --- translated method: test10 ---
int0 = (-372)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -372
FastDateFormat.getDateInstance((-372))

# Test 4968
# --- translated method: test4968 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1129
FastDateFormat.getDateInstance((-1129))

# Test 3791
# --- translated method: test3791 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
stringBuffer0 = StringBuffer()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1496
FastDateFormat.getDateInstance((-1496))

# Test 4771
# --- translated method: test4771 ---
locale0 = Locale.PRC
linkedList0 = LinkedList()
linkedHashSet0 = LinkedHashSet()
list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) linkedHashSet0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2005
FastDateFormat.getDateInstance((-2005), locale0)

# Test 5075
# --- translated method: test5075 ---
stringBuffer0 = StringBuffer()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateInstance((-1))

# Test 5007
# --- translated method: test5007 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2)
locale0 = fastDateFormat0.getLocale()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 92
FastDateFormat.getDateInstance(92)

# Test 3268
# --- translated method: test3268 ---
locale0 = Locale.PRC
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2005
FastDateFormat.getDateInstance((-2005), locale0)

# Test 3747
# --- translated method: test3747 ---
locale0 = Locale.ENGLISH
linkedList0 = LinkedList()
set0 = locale0.getUnicodeLocaleKeys()
list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0)
timeZone0 = TimeZone.getTimeZone("!WJlr't!jVUI2ccG~")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 100
FastDateFormat.getDateInstance(100, timeZone0, locale0)

# Test 2526
# --- translated method: test2526 ---
int0 = 9
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 9
FastDateFormat.getDateInstance(9)

# Test 2335
# --- translated method: test2335 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
object0 = fastDateFormat0.clone()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
list0 = fastDateFormat0.parsePattern()
stringWriter0 = StringWriter()
stringBuffer0 = stringWriter0.getBuffer()
locale0 = Locale.TRADITIONAL_CHINESE
fastDateFormat2 = FastDateFormat.getInstance("MMMM d, yyyy h:mm:ss a", locale0)
locale1 = locale0.stripExtensions()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 90
FastDateFormat.getDateInstance(90, locale0)

# Test 2149
# --- translated method: test2149 ---
int0 = 48
mockSimpleDateFormat0 = SimpleDateFormat()
timeZone0 = mockSimpleDateFormat0.getTimeZone()
timeZone1 = mockSimpleDateFormat0.getTimeZone()
locale0 = None
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 48
FastDateFormat.getDateInstance(48, timeZone0, JObject(None, JClass("java.util.Locale")))

# Test 1479
# --- translated method: test1479 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.UK
fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 1)
locale1 = Locale.CANADA_FRENCH
locale2 = Locale.ITALY
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 57
FastDateFormat.getDateInstance(57, locale2)

# Test 10
# --- translated method: test10_dup1 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.KOREAN
set0 = locale0.getUnicodeLocaleKeys()
fastDateFormat1 = FastDateFormat.getDateInstance(2, locale0)
fastDateFormat2 = FastDateFormat.getInstance("")
timeZone0 = TimeZone.getDefault()
fastDateFormat3 = FastDateFormat.getTimeInstance(0, timeZone0)
list0 = fastDateFormat0.parsePattern()
mockGregorianCalendar0 = GregorianCalendar()
date0 = mockGregorianCalendar0.getGregorianChange()
choiceFormat0 = ChoiceFormat("")
mockDate0 = Date(JLong(0))
stringBuffer0 = StringBuffer("j5dd/MlhK{_1")
stringBuffer1 = fastDateFormat2.applyRules(mockGregorianCalendar0, stringBuffer0)
fieldPosition0 = FieldPosition(JObject(None, JClass("Field")))
# Undeclared exception: java.lang.IllegalArgumentException
# Cannot format given Object as a Number
choiceFormat0.format(JObject(mockDate0, JClass("java.lang.Object")), stringBuffer1, fieldPosition0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4
# --- translated method: test4 ---
locale0 = Locale.CANADA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1171
FastDateFormat.getDateInstance(1171, locale0)

# Test 2
# --- translated method: test2 ---
timeZone0 = TimeZone.getTimeZone("dtdMr")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2099
FastDateFormat.getDateInstance(2099, timeZone0)

# Test 4
# --- translated method: test4 ---
locale0 = Locale.CANADA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1171
FastDateFormat.getDateInstance(1171, locale0)

# Test 2
# --- translated method: test2_dup2 ---
timeZone0 = TimeZone.getTimeZone("dtdMr")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2099
FastDateFormat.getDateInstance(2099, timeZone0)

# Test 184
# --- translated method: test184 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.ITALIAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 996
FastDateFormat.getDateInstance(996, timeZone0, locale0)

# Test 395
# --- translated method: test395 ---
int0 = 5043
string0 = ""
timeZone0 = TimeZone.getTimeZone("")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 5043
FastDateFormat.getDateInstance(5043, timeZone0, JObject(None, JClass("java.util.Locale")))

# Test 48
# --- translated method: test48_dup1 ---
int0 = (-355)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -355
FastDateFormat.getDateInstance((-355))

# Test 4
# --- translated method: test4_dup1 ---
timeZone0 = TimeZone.getTimeZone("")
locale0 = None
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 5043
FastDateFormat.getDateInstance(5043, timeZone0, JObject(None, JClass("java.util.Locale")))

# Test 1158
# --- translated method: test1158_dup1 ---
fastDateFormat0 = FastDateFormat.getInstance()
string0 = "The validated collection contains an element not of type "
fastDateFormat1 = FastDateFormat.getDateInstance(3)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1478
FastDateFormat.getDateInstance(1478)

# Test 60
# --- translated method: test60_dup1 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.CANADA
fastDateFormat0 = FastDateFormat.getDateInstance(1, timeZone0, locale0)
mockGregorianCalendar0 = GregorianCalendar(timeZone0)
stringBuffer0 = StringBuffer("")
stringBuffer1 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")), stringBuffer0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 982
FastDateFormat.getDateInstance(982)

# Test 88
# --- translated method: test88 ---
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
# --- translated method: test90_dup1 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1279
FastDateFormat.getDateInstance(1279, JObject(None, JClass("java.util.Locale")))

# Test 3785
# --- translated method: test3785 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 119
FastDateFormat.getDateInstance(119)

# Test 3564
# --- translated method: test3564 ---
locale0 = Locale.US
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 78
FastDateFormat.getDateInstance(78, locale0)

# Test 2472
# --- translated method: test2472 ---
locale0 = Locale.CANADA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 102
FastDateFormat.getDateInstance(102, locale0)

# Test 3510
# --- translated method: test3510 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
string0 = fastDateFormat0.toString()
parsePosition0 = ParsePosition(40)
parsePosition0.setIndex(3)
parsePosition0.setErrorIndex(0)
timeZone0 = None
locale0 = new Locale("(f2b_c@")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 40
FastDateFormat.getDateInstance(40, JObject(None, JClass("java.util.TimeZone")), locale0)

# Test 1998
# --- translated method: test1998 ---
locale0 = Locale.KOREA
zoneOffset0 = ZoneOffset.ofTotalSeconds(0)
timeZone0 = TimeZone.getTimeZone(JObject(zoneOffset0, JClass("java.time.ZoneId")))
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -14
FastDateFormat.getDateInstance((-14), timeZone0, locale0)

# Test 3903
# --- translated method: test3903 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 4
FastDateFormat.getDateInstance(4, JObject(None, JClass("java.util.TimeZone")))

# Test 1735
# --- translated method: test1735 ---
locale0 = Locale.KOREA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -14
FastDateFormat.getDateInstance((-14), JObject(None, JClass("java.util.Locale")))

# Test 2333
# --- translated method: test2333 ---
simpleTimeZone0 = SimpleTimeZone(1, " _{BNC56,[)?c")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1338
FastDateFormat.getDateTimeInstance((-1338), (-1338), JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3316
# --- translated method: test3316 ---
locale0 = Locale.KOREA
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 97
FastDateFormat.getDateTimeInstance(97, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3026
# --- translated method: test3026 ---
int0 = 668
mockSimpleDateFormat0 = SimpleDateFormat()
timeZone0 = mockSimpleDateFormat0.getTimeZone()
locale0 = Locale.ENGLISH
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 668
FastDateFormat.getDateTimeInstance((-1), 668, timeZone0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2042
# --- translated method: test2042 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -24
FastDateFormat.getDateInstance_original((-24))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2956
# --- translated method: test2956 ---
parsePosition0 = ParsePosition(40)
timeZone0 = None
string0 = "(f2b_c@"
locale0 = new Locale("(f2b_c@")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 40
FastDateFormat.getDateInstance(40, JObject(None, JClass("java.util.TimeZone")), locale0)

# Test 1614
# --- translated method: test1614 ---
mockSimpleDateFormat0 = SimpleDateFormat()
timeZone0 = mockSimpleDateFormat0.getTimeZone()
locale0 = Locale.ENGLISH
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1404
FastDateFormat.getDateTimeInstance(0, (-1404), timeZone0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2082
# --- translated method: test2082 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
string0 = "w yJ JPI^e$b2!"
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 3600000
FastDateFormat.getDateTimeInstance(0, 3600000)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3663
# --- translated method: test3663 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
fieldPosition0 = FieldPosition((-4137))
parsePosition0 = ParsePosition(3)
object0 = fastDateFormat1.parseObject("w ye JP^e$b2!", parsePosition0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Unknown class: <null>
fastDateFormat0.format(JObject(None, JClass("java.lang.Object")), stringBuffer0, fieldPosition0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3600
# --- translated method: test3600 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -24
FastDateFormat.getDateInstance((-24))

# Test 1408
# --- translated method: test1408 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
linkedList0 = LinkedList()
locale_LanguageRange0 = linkedList0.pollLast()
locale0 = Locale.KOREAN
set0 = locale0.getUnicodeLocaleKeys()
locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING
list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0, locale_FilteringMode0)
int0 = 90
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 90
FastDateFormat.getDateTimeInstance(3, 90, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3516
# --- translated method: test3516 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
locale0 = Locale.GERMAN
string0 = locale0.getDisplayCountry()
boolean0 = locale0.hasExtensions()
fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1
FastDateFormat.getDateTimeInstance(2, (-1), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3649
# --- translated method: test3649 ---
stringBuffer0 = StringBuffer()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 1)
locale0 = Locale.KOREA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2334
FastDateFormat.getDateInstance(2334, locale0)

# Test 2811
# --- translated method: test2811 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
locale0 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
string0 = "w yJ JPI^e$b2!"
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -643
FastDateFormat.getDateTimeInstance((-3763), (-643))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2810
# --- translated method: test2810 ---
int0 = 0
locale0 = Locale.KOREAN
parsePosition0 = ParsePosition(3)
parsePosition0.setIndex(0)
parsePosition0.setIndex(0)
timeZone0 = TimeZone.getDefault()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 100
FastDateFormat.getDateTimeInstance((-1829), 100, timeZone0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3433
# --- translated method: test3433 ---
locale0 = Locale.ITALY
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 95
FastDateFormat.getDateInstance(95)

# Test 2733
# --- translated method: test2733 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
string0 = "?E"
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 3600000
FastDateFormat.getDateTimeInstance(3600000, 3)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2972
# --- translated method: test2972 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -24
FastDateFormat.getDateTimeInstance((-24), (-24))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3885
# --- translated method: test3885 ---
locale0 = Locale.GERMAN
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringBuffer0 = StringBuffer()
string0 = "?E"
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 3600000
FastDateFormat.getDateTimeInstance(3600000, 3)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3447
# --- translated method: test3447 ---
locale0 = Locale.ROOT
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1858
FastDateFormat.getDateTimeInstance(865, 1858)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2884
# --- translated method: test2884 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateTimeInstance_original(1, 2)
# Declared exception: java.text.ParseException
# Format.parseObject(String) failed
fastDateFormat1.parseObject("org.apache.commons.lang.Validate")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2612
# --- translated method: test2612 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CHINA
fastDateFormat1 = FastDateFormat.getInstance("", locale0)
string0 = "\"6NEo(9"
fastDateFormat2 = FastDateFormat.getDateInstance_original(0)
fastDateFormat3 = FastDateFormat.getDateInstance(3)
parsePosition0 = ParsePosition(0)
parsePosition0.setErrorIndex((-3782))
parsePosition0.setErrorIndex(3)
object0 = fastDateFormat0.parseObject("\"6NEo(9", parsePosition0)
locale1 = Locale.forLanguageTag("|k4Y8?gO5<4mI3k")
string1 = fastDateFormat1.format((JLong(-607)))
dateFormatSymbols0 = DateFormatSymbols()
mockSimpleDateFormat0 = SimpleDateFormat("$", dateFormatSymbols0)
timeZone0 = mockSimpleDateFormat0.getTimeZone()
locale2 = Locale.ROOT
fastDateFormat4 = FastDateFormat.getDateTimeInstance(2, 0, timeZone0, locale2)
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(0, "$", 0, 1000, 1, 3, (-3115), 3, 0, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2017
# --- translated method: test2017 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
parsePosition0 = ParsePosition((-2480))
parsePosition1 = ParsePosition(0)
parsePosition1.setErrorIndex(2)
parsePosition1.setIndex(94)
parsePosition1.setIndex(1)
object0 = fastDateFormat0.parseObject("+LA/", parsePosition0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 79
FastDateFormat.getDateTimeInstance_original(68, 79)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1947
# --- translated method: test1947 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateInstance(0)
string0 = fastDateFormat0.toString()
locale0 = new Locale("(f2b_c@")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 40
FastDateFormat.getDateTimeInstance(40, 2, JObject(None, JClass("java.util.TimeZone")), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1913
# --- translated method: test1913 ---
locale0 = Locale.ROOT
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[0] = 95
intArray0[1] = (-1586)
intArray0[2] = 1
intArray0[3] = 0
intArray0[4] = 2
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 95
fastDateFormat0.parseToken("d3|m22erwh}o4$", intArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2956
# --- translated method: test2956 ---
parsePosition0 = ParsePosition(40)
timeZone0 = None
string0 = "(f2b_c@"
locale0 = new Locale("(f2b_c@")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 40
FastDateFormat.getDateInstance(40, JObject(None, JClass("java.util.TimeZone")), locale0)

# Test 3600
# --- translated method: test3600 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -24
FastDateFormat.getDateInstance((-24))

# Test 3649
# --- translated method: test3649 ---
stringBuffer0 = StringBuffer()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 1)
locale0 = Locale.KOREA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2334
FastDateFormat.getDateInstance(2334, locale0)

# Test 3433
# --- translated method: test3433 ---
locale0 = Locale.ITALY
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 95
FastDateFormat.getDateInstance(95)

# Test 1674
# --- translated method: test1674 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateInstance(0)
string0 = "QU+;GU"
string1 = fastDateFormat0.toString()
parsePosition0 = ParsePosition(40)
parsePosition0.setIndex(3)
parsePosition0.setErrorIndex(0)
timeZone0 = None
string2 = "(f2b_c@"
locale0 = new Locale("(f2b_c@")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 40
FastDateFormat.getDateInstance(40, JObject(None, JClass("java.util.TimeZone")), locale0)

# Test 853
# --- translated method: test853 ---
stringBuffer0 = StringBuffer()
fieldPosition0 = FieldPosition(1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 72
FastDateFormat.getDateInstance(72)

# Test 739
# --- translated method: test739 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateInstance(0)
string0 = "QU+;GU"
string1 = fastDateFormat0.toString()
parsePosition0 = ParsePosition(40)
parsePosition0.setIndex(3)
timeZone0 = None
string2 = "(f2b_c@"
locale0 = new Locale("(f2b_c@")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 40
FastDateFormat.getDateInstance(40, JObject(None, JClass("java.util.TimeZone")), locale0)

# Test 32
# --- translated method: test32 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CHINA
fastDateFormat1 = FastDateFormat.getInstance("", locale0)
string0 = "\"6NEo(9"
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -865
FastDateFormat.getDateInstance((-865), locale0)

# Test 30
# --- translated method: test30 ---
int0 = (-2794)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2794
FastDateFormat.getDateInstance((-2794))

# Test 14
# --- translated method: test14_dup1 ---
locale0 = None
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -891
FastDateFormat.getDateInstance((-891), JObject(None, JClass("java.util.Locale")))

# Test 2829
# --- translated method: test2829 ---
locale0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)
list0 = fastDateFormat1.parsePattern()
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, JObject(None, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))
fastDateFormat3 = FastDateFormat.getInstance()
linkedList0 = LinkedList()
mockGregorianCalendar0 = GregorianCalendar((-763), 2382, 13, 0, 1)
string0 = fastDateFormat1.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
timeZone0 = fastDateFormat0.getTimeZone()
simpleTimeZone0 = SimpleTimeZone(1, "Rr23H9{#n")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Illegal pattern component: p
FastDateFormat.getInstance("p+]0`B", JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2229
# --- translated method: test2229 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)
fastDateFormat2 = FastDateFormat.getDateInstance_original(1)
list0 = fastDateFormat1.parsePattern()
timeZone0 = None
fastDateFormat3 = FastDateFormat.getDateTimeInstance(2, 2, JObject(None, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))
fastDateFormat4 = FastDateFormat.getInstance()
mockGregorianCalendar0 = GregorianCalendar(0, (-822), 3, 0, 1)
string0 = ")a8_%$+O7V%"
choiceFormat0 = ChoiceFormat(")a8_%$+O7V%")
# Declared exception: java.text.ParseException
# Format.parseObject(String) failed
fastDateFormat3.parseObject(")a8_%$+O7V%")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1738
# --- translated method: test1738 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)
list0 = fastDateFormat1.parsePattern()
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, JObject(None, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))
mockGregorianCalendar0 = GregorianCalendar(0, (-822), 3, (-8), 1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 145
FastDateFormat.getDateTimeInstance(3186, 145)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2046
# --- translated method: test2046 ---
fastDateFormat0 = FastDateFormat.getDateInstance_original(0)
fastDateFormat1 = FastDateFormat.getInstance()
int0 = (-1772)
mockGregorianCalendar0 = GregorianCalendar(2, (-2265), (-1772), (-10), 3, 1271)
date0 = mockGregorianCalendar0.getGregorianChange()
string0 = fastDateFormat0.format(date0)
int1 = 4339
intArray0 = JArrayJObject((5), JClass("JInt"))
intArray0[0] = 3
intArray0[1] = 2
intArray0[2] = 2
intArray0[3] = 2
intArray0[4] = 3
string1 = fastDateFormat1.parseToken("Friday, October 15, 1582", intArray0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 87
FastDateFormat.getDateTimeInstance_original(87, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1248
# --- translated method: test1248 ---
fastDateFormat0 = FastDateFormat.getDateInstance_original(0)
fastDateFormat1 = FastDateFormat.getInstance()
mockGregorianCalendar0 = GregorianCalendar(2, (-2265), (-1772), (-10), 3, 1271)
date0 = mockGregorianCalendar0.getGregorianChange()
string0 = fastDateFormat0.format(date0)
int0 = 4339
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 87
FastDateFormat.getDateTimeInstance_original(87, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1389
# --- translated method: test1389 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -6663
FastDateFormat.getDateTimeInstance(0, (-6663))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2424
# --- translated method: test2424 ---
int0 = (-2331)
timeZone0 = TimeZone.getDefault()
locale0 = Locale.ENGLISH
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2331
FastDateFormat.getDateInstance((-2331), timeZone0, locale0)

# Test 2643
# --- translated method: test2643 ---
locale0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
TimeZone.getTimeZone(JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1859
# --- translated method: test1859 ---
locale0 = Locale.ROOT
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1555
FastDateFormat.getDateTimeInstance(0, (-1555), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1167
# --- translated method: test1167 ---
int0 = (-24)
locale0 = Locale.SIMPLIFIED_CHINESE
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -24
FastDateFormat.getDateInstance((-24), locale0)

# Test 1344
# --- translated method: test1344 ---
int0 = (-1555)
locale0 = Locale.ROOT
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1555
FastDateFormat.getDateTimeInstance(0, (-1555), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2727
# --- translated method: test2727 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.KOREA
locale1 = Locale.GERMAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2331
FastDateFormat.getDateInstance((-2331), locale1)

# Test 2665
# --- translated method: test2665 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[1] = 1
intArray0[2] = 1
int0 = (-1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateInstance((-1), locale0)

# Test 2586
# --- translated method: test2586 ---
locale0 = Locale.ENGLISH
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
object0 = locale0.clone()
int0 = fastDateFormat0.getMaxLengthEstimate()
locale1 = fastDateFormat0.getLocale()
locale2 = Locale.ROOT
string0 = locale0.toLanguageTag()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 20
FastDateFormat.getDateTimeInstance(20, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2331
# --- translated method: test2331 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
locale0 = Locale.ENGLISH
fastDateFormat1 = FastDateFormat.getDateInstance_original(2)
fastDateFormat2 = FastDateFormat.getDateInstance(1)
object0 = fastDateFormat0.clone()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1244
FastDateFormat.getDateTimeInstance((-1244), 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1311
# --- translated method: test1311 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -518
FastDateFormat.getDateTimeInstance(12, (-518))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1496
# --- translated method: test1496 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.KOREA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2331
FastDateFormat.getDateInstance((-2331), timeZone0, locale0)

# Test 2260
# --- translated method: test2260 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
boolean0 = fastDateFormat0.equals(JObject(None, JClass("java.lang.Object")))
locale0 = Locale.JAPAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 11
FastDateFormat.getDateTimeInstance((-1919), 11, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2570
# --- translated method: test2570 ---
locale0 = None
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 16
FastDateFormat.getDateTimeInstance(1, 16, JObject(None, JClass("java.util.Locale")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2857
# --- translated method: test2857 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
boolean0 = fastDateFormat0.equals(JObject(None, JClass("java.lang.Object")))
locale0 = Locale.ENGLISH
fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 0, locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 101
FastDateFormat.getDateTimeInstance(1, 101)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2102
# --- translated method: test2102 ---
fastDateFormat0 = FastDateFormat.getDateInstance_original(0)
fastDateFormat1 = FastDateFormat.getInstance()
mockGregorianCalendar0 = GregorianCalendar(2, (-2265), (-1772), (-10), 3, 1271)
mockDate0 = Date(JLong(2075))
boolean0 = mockGregorianCalendar0.after(mockDate0)
date0 = mockGregorianCalendar0.getGregorianChange()
string0 = fastDateFormat0.format(date0)
int0 = 4339
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 87
FastDateFormat.getDateTimeInstance_original(87, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2813
# --- translated method: test2813 ---
mockDate0 = Date(0, 0, 0, 0, (-774))
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
# Declared exception: java.text.ParseException
# Format.parseObject(String) failed
fastDateFormat0.parseObject("n_q@d>? behc:V0&")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2080
# --- translated method: test2080 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 2
intArray0[1] = 1
intArray0[2] = 1
int0 = (-1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateInstance((-1), locale0)

# Test 1662
# --- translated method: test1662 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)
list0 = fastDateFormat1.parsePattern()
timeZone0 = None
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, JObject(None, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1092
FastDateFormat.getTimeInstance(1092, JObject(None, JClass("java.util.Locale")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1661
# --- translated method: test1661 ---
int0 = 382
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 382
FastDateFormat.getDateInstance(382)

# Test 1483
# --- translated method: test1483 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)
list0 = fastDateFormat1.parsePattern()
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, JObject(None, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 1092
FastDateFormat.getTimeInstance(1092, JObject(None, JClass("java.util.Locale")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1469
# --- translated method: test1469 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 2
intArray0[1] = 1
intArray0[2] = 1
intArray0[3] = 1
fastDateFormat1 = FastDateFormat.getInstance("")
timeZone0 = None
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -762
FastDateFormat.getDateTimeInstance((-762), 3, JObject(None, JClass("java.util.TimeZone")), locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1468
# --- translated method: test1468 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 2
intArray0[1] = 1
intArray0[2] = 1
string0 = fastDateFormat0.parseToken("EEEE, MMMM d, yyyy h:mm:ss a z", intArray0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 1)
timeZone0 = TimeZone.getTimeZone("EEEE, MMMM d, yyyy h:mm:ss a z")
mockDate0 = Date(2)
boolean0 = timeZone0.inDaylightTime(mockDate0)
fastDateFormat2 = FastDateFormat.getInstance("HH:mm' Uhr 'z", timeZone0)
fastDateFormat3 = FastDateFormat.getDateTimeInstance(1, 3)
int0 = fastDateFormat2.getMaxLengthEstimate()
fastDateFormat4 = FastDateFormat.getDateTimeInstance(3, 1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -1
FastDateFormat.getTimeInstance((-1), JObject(None, JClass("java.util.TimeZone")))
} catch(Throwable t) {
verifyOracleException(t)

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
decimalFormat0 = DecimalFormat()
timeZone1 = TimeZone.getDefault()
fastDateFormat4 = FastDateFormat.getTimeInstance(0, timeZone1)
calendar0 = GregorianCalendar.getInstance()
stringBuffer0 = StringBuffer(JObject("", JClass("CharSequence")))
stringBuffer1 = fastDateFormat4.format(calendar0, stringBuffer0)
format_Field0 = None
fieldPosition0 = FieldPosition(JObject(None, JClass("Field")))
stringBuffer2 = decimalFormat0.format(JLong(0), stringBuffer1, fieldPosition0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
stringBuffer0.insert(251, 'O')
} catch(Throwable t) {
verifyOracleException(t)

# Test 1005
# --- translated method: test1005 ---
locale0 = Locale.ENGLISH
int0 = 1
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
int1 = fastDateFormat0.getMaxLengthEstimate()
locale1 = fastDateFormat0.getLocale()
string0 = locale1.getDisplayScript()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 4882
FastDateFormat.getDateInstance(4882, locale1)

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
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 3904
FastDateFormat.getDateTimeInstance_original(0, 3904)
} catch(Throwable t) {
verifyOracleException(t)

# Test 978
# --- translated method: test978 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)
list0 = fastDateFormat1.parsePattern()
timeZone0 = None
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, JObject(None, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))
mockGregorianCalendar0 = GregorianCalendar(0, (-822), 3, 0, 1)
string0 = ")a8_%$+O7V%"
choiceFormat0 = ChoiceFormat(")a8_%$+O7V%")
stringBuffer0 = StringBuffer(1)
int0 = 0
parsePosition0 = ParsePosition(0)
object0 = fastDateFormat1.parseObject("", parsePosition0)
fieldPosition0 = FieldPosition(JObject(None, JClass("Field")), 2035)
# Undeclared exception: java.lang.IllegalArgumentException
# Cannot format given Object as a Number
choiceFormat0.format(JObject(mockGregorianCalendar0, JClass("java.lang.Object")), stringBuffer0, fieldPosition0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 640
# --- translated method: test640 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
timeZone0 = TimeZone.getDefault()
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(701, "", 13, 118, 3765, 2, (-1), (-1735), 13, 2209, 2, (-4967), 2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 382
# --- translated method: test382 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
timeZone0 = TimeZone.getDefault()
locale0 = Locale.ITALIAN
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Illegal pattern component: X
FastDateFormat.getInstance("Xo}", timeZone0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2424
# --- translated method: test2424 ---
int0 = (-2331)
timeZone0 = TimeZone.getDefault()
locale0 = Locale.ENGLISH
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2331
FastDateFormat.getDateInstance((-2331), timeZone0, locale0)

# Test 1167
# --- translated method: test1167 ---
int0 = (-24)
locale0 = Locale.SIMPLIFIED_CHINESE
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -24
FastDateFormat.getDateInstance((-24), locale0)

# Test 2727
# --- translated method: test2727 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.KOREA
locale1 = Locale.GERMAN
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2331
FastDateFormat.getDateInstance((-2331), locale1)

# Test 2665
# --- translated method: test2665 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[1] = 1
intArray0[2] = 1
int0 = (-1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateInstance((-1), locale0)

# Test 1496
# --- translated method: test1496 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.KOREA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2331
FastDateFormat.getDateInstance((-2331), timeZone0, locale0)

# Test 2080
# --- translated method: test2080 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 2
intArray0[1] = 1
intArray0[2] = 1
int0 = (-1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1
FastDateFormat.getDateInstance((-1), locale0)

# Test 1661
# --- translated method: test1661 ---
int0 = 382
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 382
FastDateFormat.getDateInstance(382)

# Test 1005
# --- translated method: test1005 ---
locale0 = Locale.ENGLISH
int0 = 1
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
int1 = fastDateFormat0.getMaxLengthEstimate()
locale1 = fastDateFormat0.getLocale()
string0 = locale1.getDisplayScript()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 4882
FastDateFormat.getDateInstance(4882, locale1)

# Test 38
# --- translated method: test38 ---
locale0 = Locale.TAIWAN
set0 = locale0.getExtensionKeys()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1672
FastDateFormat.getDateInstance(1672, locale0)

# Test 30
# --- translated method: test30_dup1 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 381
FastDateFormat.getDateInstance(381)

# Test 58
# --- translated method: test58 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.ENGLISH
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2331
FastDateFormat.getDateInstance((-2331), timeZone0, locale0)

# Test 2842
# --- translated method: test2842 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2134
FastDateFormat.getDateInstance((-2134))

# Test 58
# --- translated method: test58_dup1 ---
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 141
FastDateFormat.getDateInstance(141)

# Test 32
# --- translated method: test32_dup1 ---
timeZone0 = TimeZone.getTimeZone("")
locale0 = Locale("")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 5
FastDateFormat.getDateInstance(5, timeZone0, locale0)

# Test 98
# --- translated method: test98 ---
int0 = (-695)
string0 = ""
simpleTimeZone0 = SimpleTimeZone((-695), "")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -695
FastDateFormat.getDateInstance((-695), JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
