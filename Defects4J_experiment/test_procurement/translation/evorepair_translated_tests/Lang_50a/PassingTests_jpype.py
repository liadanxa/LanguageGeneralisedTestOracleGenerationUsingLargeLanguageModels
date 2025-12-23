# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_50a\PassingTests.java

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

# Test 72
# --- translated method: test72 ---
int0 = 0
locale0 = Locale.CHINA
mockSimpleDateFormat0 = SimpleDateFormat("E\"[", locale0)
string0 = "+gS4(5=)m"
simpleTimeZone0 = SimpleTimeZone((-1327), "+gS4(5=)m")
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
# Declared exception: java.text.ParseException
# Format.parseObject(String) failed
fastDateFormat0.parseObject("E\"[")
} catch(Throwable t) {
verifyOracleException(t)

# Test 30
# --- translated method: test30 ---
locale0 = Locale("<y7BEk")
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(None, JClass("java.util.TimeZone")), locale0)
dateFormatSymbols0 = DateFormatSymbols(locale0)
mockSimpleDateFormat0 = None
mockSimpleDateFormat0 = SimpleDateFormat("kILD8=i_", dateFormatSymbols0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2168
# --- translated method: test2168 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)

# Test 2344
# --- translated method: test2344 ---
locale0 = Locale.ITALIAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
object0 = fastDateFormat0.clone()
simpleTimeZone0 = SimpleTimeZone(108, "_mhx?qV$")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -2256
FastDateFormat.getDateInstance((-2256), JObject(simpleTimeZone0, JClass("java.util.TimeZone")))

# Test 88
# --- translated method: test88 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[0] = 2
intArray0[1] = 1
intArray0[2] = 3
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 0
intArray0[6] = 2
intArray0[7] = 0
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2
fastDateFormat0.parseToken("", intArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1300
# --- translated method: test1300 ---
simpleTimeZone0 = SimpleTimeZone(0, "org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField")
string0 = simpleTimeZone0.getDisplayName()
fastDateFormat0 = FastDateFormat.getTimeInstance(0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
object0 = fastDateFormat1.clone()
mockGregorianCalendar0 = GregorianCalendar(simpleTimeZone0)
numberFormat0 = NumberFormat.getCurrencyInstance()
mockSimpleDateFormat0 = None
mockSimpleDateFormat0 = SimpleDateFormat("org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField")
} catch(Throwable t) {
verifyOracleException(t)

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

# Test 1554
# --- translated method: test1554 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 245
# --- translated method: test245 ---
simpleTimeZone0 = SimpleTimeZone(0, "org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField")
string0 = simpleTimeZone0.getDisplayName()
fastDateFormat0 = FastDateFormat.getTimeInstance(0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
mockGregorianCalendar0 = GregorianCalendar(simpleTimeZone0)
numberFormat0 = NumberFormat.getCurrencyInstance()
mockSimpleDateFormat0 = None
mockSimpleDateFormat0 = SimpleDateFormat("org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField")
} catch(Throwable t) {
verifyOracleException(t)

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

# Test 90
# --- translated method: test90_dup1 ---
locale0 = Locale.FRENCH
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
int0 = 117
string0 = "Ga$q-GNZ30lsJ)'a,C"
simpleTimeZone0 = SimpleTimeZone(3668, "Ga$q-GNZ30lsJ)'a,C")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal end day 1342
simpleTimeZone0.setEndRule(0, 1342, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 70
# --- translated method: test70 ---
locale0 = Locale.FRANCE
string0 = locale0.getDisplayScript()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
timeZone0 = TimeZone.getTimeZone("~1j$%}ve/FnW")
mockGregorianCalendar0 = GregorianCalendar(timeZone0)
boolean0 = locale0.hasExtensions()
timeZone1 = TimeZone.getDefault()
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 0
string1 = timeZone0.getDisplayName()
string2 = fastDateFormat0.parseToken("/<LM>v|edz(q1S", intArray0)
parsePosition0 = ParsePosition(0)
object0 = fastDateFormat0.parseObject("", parsePosition0)
mockGregorianCalendar0.setFirstDayOfWeek(0)
stringBuffer0 = None
stringBuffer0 = StringBuffer(JObject(None, JClass("java.lang.String")))

# Test 14
# --- translated method: test14 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(791, 1)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, (-592))
string0 = fastDateFormat0.toString()
locale0 = fastDateFormat1.getLocale()
string1 = ""
simpleTimeZone0 = SimpleTimeZone(3, "", 5, 1, 0, 1, 0, 2, 2, 791, 3)
calendar0 = GregorianCalendar.getInstance(JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
decimalFormatSymbols0 = DecimalFormatSymbols(locale0)
decimalFormat0 = DecimalFormat(string1, decimalFormatSymbols0)
long0 = (JLong(-181))
stringBuffer0 = None
format_Field0 = None
int0 = (-2572)
fieldPosition0 = FieldPosition(format_Field0, int0)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
decimalFormat0.format(long0, stringBuffer0, fieldPosition0)
} catch(Throwable t) {
verifyOracleException(t)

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

# Test 647
# --- translated method: test647 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
mockDate0 = Date(3, 1, (-1686), 0, 0, Integer.MIN_VALUE)
string0 = fastDateFormat0.format(JObject(mockDate0, JClass("java.util.Date")))
fastDateFormat0.init()
fastDateFormat1 = FastDateFormat.getDateInstance_original(0)
# Undeclared exception: java.time.DateTimeException
# Invalid ID for region-based ZoneId, invalid format: Monday, May 31, 1830 8:45:52 PM GMT
ZoneId.of("Monday, May 31, 1830 8:45:52 PM GMT")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1285
# --- translated method: test1285 ---
int0 = 1
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0)
locale0 = Locale.KOREAN
calendar0 = GregorianCalendar.getInstance(locale0)
stringBuffer0 = None
linkedList0 = LinkedList()
char0 = '7'
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 12
FastDateFormat.getDateInstance_original(12)
} catch(Throwable t) {
verifyOracleException(t)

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

# Test 2124
# --- translated method: test2124 ---
fastDateFormat0 = FastDateFormat.getDateInstance_original(1)
fastDateFormat1 = FastDateFormat.getDateTimeInstance_original(3, 1)
fastDateFormat2 = FastDateFormat.getDateTimeInstance(0, 3)
zoneOffset0 = ZoneOffset.MAX
zoneRules0 = zoneOffset0.getRules()
zoneRules1 = zoneOffset0.getRules()
timeZone0 = TimeZone.getTimeZone(JObject(zoneOffset0, JClass("java.time.ZoneId")))
int0 = fastDateFormat1.hashCode()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -5129
FastDateFormat.getDateTimeInstance_original(0, (-5129))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2007
# --- translated method: test2007 ---
int0 = 1
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0)
locale0 = Locale.KOREAN
calendar0 = GregorianCalendar.getInstance(locale0)
linkedList0 = LinkedList()
char0 = '7'
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 12
FastDateFormat.getDateInstance_original(12)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1102
# --- translated method: test1102 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
list0 = fastDateFormat0.parsePattern()
mockDate0 = Date(0, 0, 0)
string0 = fastDateFormat0.format(JObject(mockDate0, JClass("java.util.Date")))
fastDateFormat0.init()
fastDateFormat0.init()
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(3, "C;%9nnF", (-1), 0, 325, (-1), Integer.MIN_VALUE, 1, 3, (-196), 662, (-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 616
# --- translated method: test616 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.KOREAN
calendar0 = GregorianCalendar.getInstance(locale0)
linkedList0 = LinkedList()
string0 = locale0.getExtension('n')
timeZone0 = TimeZone.getDefault()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 2, timeZone0, locale0)
linkedHashSet0 = LinkedHashSet()
int0 = calendar0.getWeeksInWeekYear()
list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) linkedHashSet0)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
fastDateFormat0.format(JLong(5), JObject(None, JClass("StringBuffer")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 491
# --- translated method: test491 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
list0 = fastDateFormat0.parsePattern()
mockDate0 = Date(0, 0, 0)
string0 = fastDateFormat0.format(JObject(mockDate0, JClass("java.util.Date")))
fastDateFormat0.init()
fastDateFormat0.init()
fastDateFormat1 = FastDateFormat.getDateInstance_original(0)
# Undeclared exception: java.time.DateTimeException
# Invalid ID for region-based ZoneId, invalid format: Sunday, December 31, 1899 12:00:00 AM GMT
ZoneId.of("Sunday, December 31, 1899 12:00:00 AM GMT")
} catch(Throwable t) {
verifyOracleException(t)

# Test 28
# --- translated method: test28 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
list0 = fastDateFormat0.parsePattern()
mockDate0 = Date(3, 1, (-1686), 0, 0, Integer.MIN_VALUE)
string0 = fastDateFormat0.format(JObject(mockDate0, JClass("java.util.Date")))
fastDateFormat0.init()
fastDateFormat0.init()
fastDateFormat1 = FastDateFormat.getDateInstance_original(0)
# Undeclared exception: java.time.DateTimeException
# Invalid ID for region-based ZoneId, invalid format: Monday, May 31, 1830 8:45:52 PM GMT
ZoneId.of("Monday, May 31, 1830 8:45:52 PM GMT")
} catch(Throwable t) {
verifyOracleException(t)

# Test 12
# --- translated method: test12 ---
int0 = 1
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0)
locale0 = Locale.KOREAN
calendar0 = GregorianCalendar.getInstance(locale0)
stringBuffer0 = None
linkedList0 = LinkedList()
# Undeclared exception: java.lang.IllegalArgumentException
# Ill-formed extension key: 7
locale0.getExtension('7')
} catch(Throwable t) {
verifyOracleException(t)

# Test 5221
# --- translated method: test5221 ---
fastDateFormat0 = FastDateFormat.getInstance()
fastDateFormat1 = FastDateFormat.getDateTimeInstance_original(2, 0)
object0 = Object()
simpleTimeZone0 = SimpleTimeZone(1, " at index: ")
locale0 = Locale("uP%v")
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1, JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
mockGregorianCalendar0 = GregorianCalendar(simpleTimeZone0, locale0)
stringBuffer0 = StringBuffer(JObject("uP%v", JClass("CharSequence")))
stringBuffer1 = fastDateFormat2.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")), stringBuffer0)
mockDate0 = Date(0, 1, 2, 1, 3, (-1237))
boolean0 = simpleTimeZone0.inDaylightTime(mockDate0)
stringBuffer2 = fastDateFormat2.applyRules(mockGregorianCalendar0, stringBuffer1)
fieldPosition0 = FieldPosition(JObject(None, JClass("Field")), 1999)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Unknown class: java.lang.Object
fastDateFormat1.format(object0, stringBuffer2, fieldPosition0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4289
# --- translated method: test4289 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(2, 3)
int0 = 91
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(2, "VSw'B#4V ", 91, 117, 1, 0, 3, (-1717), 117, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3790
# --- translated method: test3790 ---
locale0 = Locale.CANADA
set0 = locale0.getExtensionKeys()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
mockSimpleDateFormat0 = SimpleDateFormat()
timeZone0 = mockSimpleDateFormat0.getTimeZone()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 1, timeZone0, locale0)
boolean0 = fastDateFormat0.equals(set0)
calendar0 = GregorianCalendar.getInstance(locale0)
string0 = None
decimalFormat0 = None
decimalFormat0 = DecimalFormat(JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1970
# --- translated method: test1970_dup1 ---
locale0 = Locale.CANADA
set0 = locale0.getExtensionKeys()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
boolean0 = fastDateFormat0.equals(set0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -627
FastDateFormat.getTimeInstance((-627), locale0)
} catch(Throwable t) {
verifyOracleException(t)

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

# Test 62
# --- translated method: test62_dup1 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.ROOT
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3, locale0)
charArray0 = new char[3]
charArray0[0] = 'Z'
charArray0[1] = 'j'
charArray0[2] = 'B'
charBuffer0 = CharBuffer.wrap(charArray0)
charBuffer1 = CharBuffer.wrap(JObject(charBuffer0, JClass("CharSequence")))
# Undeclared exception: java.time.format.DateTimeParseException
# Text 'ZjB' could not be parsed at index 0
MockZonedDateTime.parse(JObject(charBuffer1, JClass("CharSequence")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 815
# --- translated method: test815 ---
fastDateFormat0 = FastDateFormat.getInstance()
string0 = fastDateFormat0.getPattern()
locale0 = Locale.TAIWAN
boolean0 = locale0.hasExtensions()
string1 = locale0.getDisplayScript(JObject(None, JClass("java.util.Locale")))
stringArray0 = Locale.getISOCountries()
Locale.setDefault(locale0)
object0 = locale0.clone()
fastDateFormat1 = FastDateFormat.getInstance("M/d/yy h:mm a", locale0)
int0 = 0
timeZone0 = None
fastDateFormat2 = FastDateFormat.getDateTimeInstance(1, 0, JObject(None, JClass("java.util.TimeZone")))
int1 = fastDateFormat0.getMaxLengthEstimate()
string2 = "UUma4i4:Z#8R"
fastDateFormat3 = FastDateFormat.getDateTimeInstance(3, 1)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
FastDateFormat.getTimeZoneDisplay(JObject(None, JClass("java.util.TimeZone")), False, 0, JObject(None, JClass("java.util.Locale")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 183
# --- translated method: test183 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
int0 = 0
int1 = (-1)
string0 = ""
int2 = 1
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(0, "", 563, 0, (-1), 1, 0, 0, (-1), 0, 0, 1, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1022
# --- translated method: test1022 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
locale0 = Locale.CHINA
timeZone0 = None
fastDateFormat1 = FastDateFormat.getTimeInstance(1, JObject(None, JClass("java.util.TimeZone")), locale0)
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(660, "No date time pattern for locale: ", 3, 1, 1, 1345, 60000, (-1350), 3, 93)
} catch(Throwable t) {
verifyOracleException(t)

# Test 847
# --- translated method: test847 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
mockSimpleDateFormat0 = SimpleDateFormat()
locale0 = Locale.CHINESE
dateFormat0 = DateFormat.getDateInstance(1, locale0)

# Test 514
# --- translated method: test514 ---
fastDateFormat0 = FastDateFormat.getInstance()
string0 = fastDateFormat0.getPattern()
locale0 = Locale.TAIWAN
boolean0 = locale0.hasExtensions()
string1 = locale0.getDisplayScript(JObject(None, JClass("java.util.Locale")))
stringArray0 = Locale.getISOCountries()
Locale.setDefault(locale0)
object0 = locale0.clone()
fastDateFormat1 = FastDateFormat.getInstance("M/d/yy h:mm a", locale0)
int0 = 0
fastDateFormat2 = FastDateFormat.getDateTimeInstance(1, 0, JObject(None, JClass("java.util.TimeZone")))
int1 = fastDateFormat0.getMaxLengthEstimate()
string2 = "UUma4i4:Z#8R"
fastDateFormat3 = FastDateFormat.getDateTimeInstance(3, 1)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
FastDateFormat.getTimeZoneDisplay(JObject(None, JClass("java.util.TimeZone")), False, 0, JObject(None, JClass("java.util.Locale")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 12
# --- translated method: test12_dup1 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
int0 = 0
int1 = 0
string0 = ""
int2 = 1
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(0, "", 563, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3717
# --- translated method: test3717 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CHINA
fastDateFormat1 = FastDateFormat.getInstance("", locale0)
string0 = "\"6NEo(9"
fastDateFormat2 = FastDateFormat.getDateInstance_original(0)
fastDateFormat3 = FastDateFormat.getDateInstance(3)

# Test 3663
# --- translated method: test3663 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)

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

# Test 2612
# --- translated method: test2612 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CHINA
fastDateFormat1 = FastDateFormat.getInstance("", locale0)
string0 = "\"6NEo(9"
fastDateFormat2 = FastDateFormat.getDateInstance_original(0)
fastDateFormat3 = FastDateFormat.getDateInstance(3)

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

# Test 1099
# --- translated method: test1099 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
parsePosition0 = ParsePosition((-2480))
parsePosition1 = ParsePosition(0)
parsePosition1.setIndex(94)
timeZone0 = None
parsePosition1.setIndex(1)
object0 = fastDateFormat0.parseObject("+LA/", parsePosition0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 79
FastDateFormat.getDateTimeInstance_original(103, 79)
} catch(Throwable t) {
verifyOracleException(t)

# Test 152
# --- translated method: test152_dup1 ---
int0 = 0
locale0 = Locale.ENGLISH
locale1 = Locale.US
linkedList0 = LinkedList()
charset0 = Charset.defaultCharset()
set0 = charset0.aliases()
locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING
charset1 = Charset.defaultCharset()
list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0, locale_FilteringMode0)
locale_FilteringMode1 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES
list1 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) list0, locale_FilteringMode1)
string0 = locale0.getDisplayVariant(locale1)
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
mockDate0 = None
mockDate0 = Date("org.apache.commons.lang.time.FastDateFormat$TextField")
} catch(Throwable t) {
verifyOracleException(t)

# Test 96
# --- translated method: test96_dup1 ---
int0 = 0
locale0 = Locale.ENGLISH
locale1 = Locale.US
linkedList0 = LinkedList()
charset0 = Charset.defaultCharset()
set0 = charset0.aliases()
locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING
list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0, locale_FilteringMode0)
locale_FilteringMode1 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES
list1 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) list0, locale_FilteringMode1)
string0 = locale0.getDisplayVariant(locale1)
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
mockDate0 = None
mockDate0 = Date("org.apache.commons.lang.time.FastDateFormat$TextField")
} catch(Throwable t) {
verifyOracleException(t)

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

# Test 2229
# --- translated method: test2229 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 2643
# --- translated method: test2643 ---
locale0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1662
# --- translated method: test1662 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1483
# --- translated method: test1483 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 1468
# --- translated method: test1468 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)

# Test 978
# --- translated method: test978 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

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

# Test 381
# --- translated method: test381 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)

# Test 90
# --- translated method: test90_dup2 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateInstance(0)

# Test 84
# --- translated method: test84 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
timeZone0 = fastDateFormat0.getTimeZone()
fastDateFormat1 = FastDateFormat.getDateInstance(1)

# Test 5843
# --- translated method: test5843 ---
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0)
string0 = fastDateFormat0.getPattern()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0)
string1 = fastDateFormat1.getPattern()
timeZone0 = TimeZone.getDefault()
locale1 = None
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1, timeZone0, JObject(None, JClass("java.util.Locale")))
locale2 = Locale.FRANCE
locale3 = Locale.forLanguageTag("ahh'\u65F6'mm'\u5206'ss'\u79D2' z")
fastDateFormat3 = FastDateFormat.getDateInstance(2, timeZone0, locale3)

# Test 5749
# --- translated method: test5749 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(None, JClass("java.util.Locale")))
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 695
FastDateFormat.getDateInstance(695)

# Test 5233
# --- translated method: test5233 ---
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 2469
FastDateFormat.getDateInstance(2469)

# Test 3645
# --- translated method: test3645 ---
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
string0 = fastDateFormat0.getPattern()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0)
string1 = fastDateFormat1.getPattern()
timeZone0 = TimeZone.getDefault()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 31
FastDateFormat.getDateInstance(31)

# Test 4087
# --- translated method: test4087 ---
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0)
string0 = fastDateFormat0.getPattern()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0)
string1 = fastDateFormat1.getPattern()
timeZone0 = TimeZone.getDefault()
locale1 = None
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1, timeZone0, JObject(None, JClass("java.util.Locale")))
locale2 = Locale.FRANCE
int0 = (-1893)
fastDateFormat3 = FastDateFormat.getDateInstance(1)

# Test 2304
# --- translated method: test2304 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(None, JClass("java.util.Locale")))
string0 = "k_ch?m`KS2"
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 695
FastDateFormat.getDateInstance(695)

# Test 5368
# --- translated method: test5368 ---
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0)
string0 = fastDateFormat0.getPattern()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0)
string1 = fastDateFormat1.getPattern()
timeZone0 = TimeZone.getDefault()
locale1 = None
fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1, timeZone0, JObject(None, JClass("java.util.Locale")))
locale2 = Locale.FRANCE
int0 = (-1893)
locale3 = Locale.forLanguageTag("ahh'\u65F6'mm'\u5206'ss'\u79D2' z")
fastDateFormat3 = FastDateFormat.getDateInstance(2, timeZone0, locale3)
fastDateFormat4 = FastDateFormat.getDateInstance(1)

# Test 1310
# --- translated method: test1310 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
mockGregorianCalendar0 = GregorianCalendar((-12), 1, 2)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3)
choiceFormat0 = ChoiceFormat("")
object0 = fastDateFormat0.clone()
stringBuffer0 = StringBuffer()
linkedList0 = LinkedList()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) None)
locale0 = Locale.CANADA
fastDateFormat2 = FastDateFormat.getDateInstance(2, locale0)

# Test 621
# --- translated method: test621 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
simpleTimeZone0 = SimpleTimeZone(3, "org.apache.commons.lang.time.FastDateFormat$TimeZoneDisplayKey")
locale0 = Locale.ITALIAN
string0 = simpleTimeZone0.getDisplayName(locale0)
locale1 = Locale.ITALY
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale1)
locale2 = Locale.TAIWAN
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale2)

# Test 579
# --- translated method: test579 ---
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.getPattern()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0)
string1 = fastDateFormat1.getPattern()
timeZone0 = TimeZone.getDefault()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style 60034
FastDateFormat.getTimeInstance(60034, timeZone0, locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 500
# --- translated method: test500 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
mockGregorianCalendar0 = GregorianCalendar((-12), 1, 2)
fastDateFormat1 = FastDateFormat.getInstance()
choiceFormat0 = ChoiceFormat("")
fastDateFormat2 = JObject(fastDateFormat0.clone(), JClass("org.apache.commons.lang.time.FastDateFormat"))
stringBuffer0 = StringBuffer("")
linkedList0 = LinkedList()
list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) None)
locale0 = Locale.lookup(linkedList0, list0)
fastDateFormat3 = FastDateFormat.getDateInstance(1, JObject(None, JClass("java.util.Locale")))

# Test 184
# --- translated method: test184 ---
locale0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(None, JClass("java.util.Locale")))
int0 = (-416)
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(3, "k_ch?m`KS2", 2, 3, 0, (-416), (-416), 3, 0, 1, 0, 1, 3)
} catch(Throwable t) {
verifyOracleException(t)

# Test 134
# --- translated method: test134 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
mockGregorianCalendar0 = GregorianCalendar((-12), 1, 2)
fastDateFormat1 = FastDateFormat.getInstance()
choiceFormat0 = ChoiceFormat("")
object0 = fastDateFormat0.clone()
stringBuffer0 = StringBuffer("")
fieldPosition0 = FieldPosition(JObject(None, JClass("Field")), 6)
parsePosition0 = ParsePosition(36)
object1 = fastDateFormat0.parseObject("", parsePosition0)
# Undeclared exception: java.lang.IllegalArgumentException
# Cannot format given Object as a Number
choiceFormat0.format(JObject(None, JClass("java.lang.Object")), stringBuffer0, fieldPosition0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 133
# --- translated method: test133 ---
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.getPattern()
timeZone0 = TimeZone.getDefault()
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone((-2262), "yyyy'\u5E74'M'\u6708'd'\u65E5' EEEE ahh'\u65F6'mm'\u5206'ss'\u79D2' z", 117, 2, 0, 2, 117, 1, 122, 117, 703, 10, 1186)
} catch(Throwable t) {
verifyOracleException(t)

# Test 54
# --- translated method: test54 ---
locale0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(None, JClass("java.util.Locale")))
simpleTimeZone0 = SimpleTimeZone(2, "k_ch?m`KS2")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal time style -416
FastDateFormat.getTimeInstance((-416), JObject(simpleTimeZone0, JClass("java.util.TimeZone")), JObject(None, JClass("java.util.Locale")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1688
# --- translated method: test1688 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
simpleTimeZone0 = SimpleTimeZone((-118), "EEEE, MMMM d, yyyy h:mm:ss a z")
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -1310
FastDateFormat.getDateInstance((-1310), JObject(simpleTimeZone0, JClass("java.util.TimeZone")))

# Test 1674
# --- translated method: test1674 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
timeZone0 = TimeZone.getDefault()
locale0 = Locale.CHINA
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -919
FastDateFormat.getDateInstance((-919), timeZone0, locale0)

# Test 2346
# --- translated method: test2346_dup1 ---
locale0 = Locale.GERMAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.getPattern()
locale1 = Locale.GERMAN
boolean0 = locale1.hasExtensions()
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 113
FastDateFormat.getDateInstance(113, locale0)

# Test 1952
# --- translated method: test1952 ---
timeZone0 = TimeZone.getDefault()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, timeZone0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 95
FastDateFormat.getDateInstance(95)

# Test 2286
# --- translated method: test2286 ---
int0 = 1
timeZone0 = TimeZone.getDefault()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, timeZone0)
int1 = 95
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 95
FastDateFormat.getDateInstance(95)

# Test 2347
# --- translated method: test2347 ---
int0 = 1
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 118
FastDateFormat.getDateInstance(118)

# Test 1961
# --- translated method: test1961 ---
int0 = 1
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
string0 = fastDateFormat0.format(JLong(1))
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 118
FastDateFormat.getDateInstance(118)

# Test 1015
# --- translated method: test1015 ---
timeZone0 = TimeZone.getTimeZone("")
locale0 = Locale.FRANCE
locale1 = Locale.JAPAN
string0 = locale0.getDisplayName(locale1)
string1 = locale0.getDisplayName(locale1)
fastDateFormat0 = FastDateFormat("", timeZone0, locale0)
fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0, locale0)
parsePosition0 = ParsePosition((-907))
fastDateFormat2 = FastDateFormat.getDateTimeInstance(0, 3)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style -45
FastDateFormat.getDateInstance((-45))

# Test 961
# --- translated method: test961 ---
int0 = 0
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
# Declared exception: java.text.ParseException
# Format.parseObject(String) failed
fastDateFormat0.parseObject("mG+v;(NyB#^/sE:F)")
} catch(Throwable t) {
verifyOracleException(t)

# Test 935
# --- translated method: test935 ---
locale0 = Locale.JAPAN
fastDateFormat0 = FastDateFormat.getTimeInstance(1, locale0)
calendar0 = GregorianCalendar.getInstance()
string0 = fastDateFormat0.format(calendar0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 1)
fieldPosition0 = FieldPosition(JObject(None, JClass("Field")), 901)
stringBuffer0 = StringBuffer(JObject("/nZhxaYRlcf_2l/@", JClass("CharSequence")))
fastDateFormat2 = FastDateFormat.getDateInstance(1, locale0)

# Test 843
# --- translated method: test843 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
string0 = ""
mockDate0 = None
mockDate0 = Date("")
} catch(Throwable t) {
verifyOracleException(t)

# Test 249
# --- translated method: test249 ---
locale0 = Locale.JAPAN
fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0)
calendar0 = GregorianCalendar.getInstance()
string0 = fastDateFormat0.format(calendar0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 1)
simpleTimeZone0 = None
simpleTimeZone0 = SimpleTimeZone(1, "/nZhxaYRlcf_2l/@", 93, 1, 1, 2, 0, 3, 3, (-1189), 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 42
# --- translated method: test42 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
mockDate0 = None
mockDate0 = Date("")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24_dup2 ---
int0 = 0
timeZone0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(None, JClass("java.util.TimeZone")))
int1 = (-1)
int2 = 1
locale0 = Locale.ROOT
mockSimpleDateFormat0 = None
mockSimpleDateFormat0 = SimpleDateFormat("UF.cN2`'A", locale0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 282
# --- translated method: test282 ---
locale0 = Locale.GERMAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1392
FastDateFormat.getDateInstance_original(1392)
} catch(Throwable t) {
verifyOracleException(t)

# Test 72
# --- translated method: test72_dup1 ---
string0 = "yng5B|^1Jv47rfnuL"
simpleTimeZone0 = SimpleTimeZone(786, "yng5B|^1Jv47rfnuL")
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
int0 = 0
int1 = (-3515)
string1 = None
simpleTimeZone1 = None
simpleTimeZone1 = SimpleTimeZone(0, JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 9780
# --- translated method: test9780 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 1)
fastDateFormat2 = FastDateFormat.getDateInstance(3)

# Test 1593
# --- translated method: test1593 ---
zoneOffset0 = ZoneOffset.MIN
timeZone0 = TimeZone.getTimeZone(JObject(zoneOffset0, JClass("java.time.ZoneId")))
locale0 = Locale.GERMANY
Locale.setDefault(locale0)
locale1 = Locale.UK
string0 = locale0.getDisplayName(locale1)
string1 = locale0.getDisplayScript()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, timeZone0, locale0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
FastDateFormat.getDateInstance(0)
