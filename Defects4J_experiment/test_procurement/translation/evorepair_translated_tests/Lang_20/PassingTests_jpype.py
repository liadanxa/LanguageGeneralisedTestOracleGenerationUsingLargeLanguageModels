# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_20\PassingTests.java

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
from java.nio import Buffer
from java.nio import CharBuffer
from java.text import DateFormat
from java.text import SimpleDateFormat
from java.time import Clock
from java.time import Instant
from java.time import LocalDate
from java.time import ZoneId
from java.time import ZonedDateTime
from java.time.chrono import HijrahDate
from java.time.chrono import MinguoDate
from java.util import ArrayDeque
from java.util import ArrayList
from java.util import Calendar
from java.util import Collection
from java.util import Collections
from java.util import Comparator
from java.util import Date
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import Iterator
from java.util import LinkedHashSet
from java.util import LinkedList
from java.util import List
from java.util import ListIterator
from java.util import Locale
from java.util import Map
from java.util import PriorityQueue
from java.util import Random
from java.util import ServiceLoader
from java.util import Set
from java.util import SimpleTimeZone
from java.util import SortedSet
from java.util import Spliterator
from java.util import Stack
from java.util import TimeZone
from java.util import TreeSet
from java.util import Vector
from java.util.function import Consumer
from java.util.function import Predicate
from java.util.stream import Stream
from org.apache.commons.lang3 import StringUtils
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

# Test 2379
# --- translated method: test2379 ---
string0 = StringUtils.trimToEmpty("IllegalAccessException occurred")
int0 = StringUtils.indexOfDifference(JObject("IllegalAccessException occurred", JClass("CharSequence")), JObject("IllegalAccessException occurred", JClass("CharSequence")))
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[1] = JObject("IllegalAccessException occurred", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, "Minimum abbreviation width with offset is 7")

# Test 1533
# --- translated method: test1533 ---
string0 = StringUtils.trimToEmpty("IllegalAccessException occurred")
int0 = StringUtils.indexOfDifference(JObject("IllegalAccessException occurred", JClass("CharSequence")), JObject("IllegalAccessException occurred", JClass("CharSequence")))
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[1] = JObject("IllegalAccessException occurred", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, "Minimum abbreviation width with offset is 7")

# Test 592
# --- translated method: test592 ---
string0 = StringUtils.chomp("")
int0 = StringUtils.indexOfIgnoreCase(JObject("", JClass("CharSequence")), JObject("", JClass("CharSequence")), 0)
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
object0 = Object()
objectArray0[1] = object0
string1 = StringUtils.join(objectArray0, "Array and element cannot both be None")

# Test 34
# --- translated method: test34 ---
string0 = StringUtils.chomp("")
int0 = StringUtils.indexOfIgnoreCase(JObject("", JClass("CharSequence")), JObject("", JClass("CharSequence")), 0)
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
object0 = Object()
objectArray0[1] = object0
string1 = StringUtils.join(objectArray0, "Array and element cannot both be None")

# Test 607
# --- translated method: test607 ---
string0 = "\\u000"
stringArray0 = StringUtils.splitByWholeSeparator(string0, "mtbHl")
boolean0 = StringUtils.isAlpha("mtbHl")
string1 = StringUtils.join((Object[]) stringArray0, string0, 2616, 2616)

# Test 503
# --- translated method: test503 ---
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(1)
string0 = StringUtils.replaceChars("org.apache.commons.lang3.StringUtils", 'q', 'T')
boolean0 = StringUtils.isAlpha("org.apache.commons.lang3.StringUtils")
string1 = StringUtils.join((Object[]) locale_FilteringModeArray0, "org.apache.commons.lang3.StringUtils", 0, 0)

# Test 92
# --- translated method: test92 ---
char0 = 'k'
string0 = StringUtils.reverseDelimited(" in an array of ", 'k')
boolean0 = StringUtils.isAlphaSpace(" in an array of ")
int0 = StringUtils.indexOfAnyBut(JObject(" in an array of ", JClass("CharSequence")), JObject(" in an array of ", JClass("CharSequence")))
string1 = StringUtils.substring(" in an array of ", 13)
arrayDeque0 = ArrayDeque()
boolean1 = arrayDeque0.remove(JObject("of ", JClass("java.lang.Object")))
locale_FilteringMode0 = Locale.FilteringMode.EXTENDED_FILTERING
boolean2 = arrayDeque0.add(locale_FilteringMode0)
iterator0 = arrayDeque0.iterator()
boolean3 = arrayDeque0.remove(JObject("of ", JClass("java.lang.Object")))
string2 = "normalize"
string3 = StringUtils.join(iterator0, "normalize")

# Test 86
# --- translated method: test86 ---
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(1)
locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING
locale_FilteringModeArray0[0] = locale_FilteringMode0
string0 = StringUtils.join(locale_FilteringModeArray0)

# Test 52
# --- translated method: test52 ---
string0 = "kRmS)fc(]Y]EKi|"
string1 = StringUtils.mid("kRmS)fc(]Y]EKi|", 577, 577)
string2 = StringUtils.capitalize("")
string3 = ""
boolean0 = StringUtils.containsNone(JObject("", JClass("CharSequence")), "")
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("", JClass("java.lang.Object"))
string4 = StringUtils.join(objectArray0)

# Test 1149
# --- translated method: test1149 ---
charSequence0 = None
int0 = StringUtils.countMatches(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
stack0 = Stack()
listIterator0 = stack0.listIterator()
string0 = StringUtils.join((Iterator<?>) listIterator0, "9qR~Ha1D")
int1 = StringUtils.indexOfAny(JObject("", JClass("CharSequence")), "defects4j.instrumentation.enabled")
boolean0 = StringUtils.containsIgnoreCase("", "")
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(stack0, JClass("java.lang.Object"))
locale_Category0 = Locale.Category.DISPLAY
boolean1 = stack0.add(locale_Category0)
objectArray0[2] = JObject("9qR~Ha1D", JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, "")

# Test 871
# --- translated method: test871 ---
string0 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-3696), (-3696))
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
object0 = Object()
objectArray0[4] = object0
objectArray0[5] = JObject(None, JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0)
string2 = StringUtils.repeat('W', 65)
string3 = StringUtils.normalizeSpace("QC6W%!$")
boolean0 = StringUtils.equalsIgnoreCase("java.lang.Object@17281a78", ", Length: ")
stringArray0 = StringUtils.split(JObject(None, JClass("java.lang.String")))
string4 = StringUtils.join(objectArray0, 'W')

# Test 853
# --- translated method: test853 ---
string0 = StringUtils.chomp("")
string1 = StringUtils.chomp("")
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray1 = StringUtils.stripAll(stringArray0, "")
string2 = StringUtils.join((Object[]) stringArray0, '4')
boolean0 = StringUtils.containsIgnoreCase("", "")
locale_Category0 = Locale.Category.DISPLAY
stack0 = Stack()
boolean1 = stack0.add(locale_Category0)
string3 = StringUtils.join((Object[]) stringArray1, "IllegalAccessException occurred")

# Test 52
# --- translated method: test52_dup1 ---
int0 = StringUtils.countMatches(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
boolean0 = StringUtils.equals(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
stack0 = Stack()
listIterator0 = stack0.listIterator()
string0 = StringUtils.join((Iterator<?>) listIterator0, "9qR~Ha1D")
int1 = StringUtils.indexOfAny(JObject("", JClass("CharSequence")), "defects4j.instrumentation.enabled")
boolean1 = StringUtils.containsIgnoreCase("", "")
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(stack0, JClass("java.lang.Object"))
locale_Category0 = Locale.Category.DISPLAY
boolean2 = stack0.add(locale_Category0)
objectArray0[2] = JObject("9qR~Ha1D", JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, "")

# Test 3100
# --- translated method: test3100 ---
objectArray0 = JArray(JClass("java.lang.Object"))(3)
object0 = Object()
objectArray0[1] = object0
object1 = Object()
objectArray0[2] = object1
object2 = Object()
object3 = Object()
object4 = Object()
object5 = Object()
object6 = Object()
string0 = StringUtils.join(objectArray0, 'd')

# Test 14
# --- translated method: test14 ---
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(2)
charBuffer0 = CharBuffer.allocate(656)
charBuffer1 = charBuffer0.compact()
charBufferArray0[0] = charBuffer0
charBuffer2 = CharBuffer.wrap(JObject(charBuffer0, JClass("CharSequence")))
charBufferArray0[1] = charBuffer2
charBuffer3 = CharBuffer.allocate(656)
string0 = StringUtils.join(charBufferArray0)

# Test 1695
# --- translated method: test1695 ---
string0 = StringUtils.substringAfterLast(", Length: 0", " is not in the range '0' - '9'")
int0 = StringUtils.ordinalIndexOf("", ", Length: 0", 4324)
boolean0 = StringUtils.isAllLowerCase(" is not in the range '0' - '9'")
string1 = StringUtils.chop("zfF")
string2 = StringUtils.chomp(" is not in the range '0' - '9'")
stringArray0 = StringUtils.split("zf", " is not in the range '0' - '9'", 4324)
string3 = StringUtils.join((Object[]) stringArray0)

# Test 469
# --- translated method: test469 ---
stringArray0 = StringUtils.splitPreserveAllTokens("The character ", 'G')
string0 = StringUtils.join((Locale.Category[]) None)
string1 = StringUtils.removeEndIgnoreCase("P/9K(#+DjRDDQ*vIy~-", "The character ")
string2 = StringUtils.join((Object[]) None, 'G', 3828, 3828)

# Test 100
# --- translated method: test100 ---
string0 = StringUtils.reverse("|t;m#K=Qk")
int0 = StringUtils.lastIndexOfAny("|t;m#K=Qk", (CharSequence[]) None)
stringArray0 = StringUtils.splitPreserveAllTokens("kQ=K#m;t|", 'j')
string1 = StringUtils.join((Locale.Category[]) None)
string2 = StringUtils.removeEndIgnoreCase(JObject(None, JClass("java.lang.String")), " is less than 0: ")
string3 = StringUtils.join((Object[]) stringArray0, 'j', (-1), (-1))

# Test 42
# --- translated method: test42 ---
objectArray0 = JArray(JClass("java.lang.Object"))(3)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
string0 = None
string1 = StringUtils.join(objectArray0, JObject(None, JClass("java.lang.String")))

# Test 28
# --- translated method: test28 ---
stringArray0 = StringUtils.splitPreserveAllTokens("t0rtuUDxC", ';')
objectArray0 = JArray(JClass("java.lang.Object"))(8)
objectArray0[0] = JObject("t0rtuUDxC", JClass("java.lang.Object"))
objectArray0[1] = JObject("t0rtuUDxC", JClass("java.lang.Object"))
objectArray0[2] = JObject("t0rtuUDxC", JClass("java.lang.Object"))
object0 = Object()
objectArray0[3] = object0
objectArray0[4] = JObject("t0rtuUDxC", JClass("java.lang.Object"))
object1 = Object()
objectArray0[5] = object1
object2 = Object()
objectArray0[6] = object2
objectArray0[7] = JObject("t0rtuUDxC", JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, 'p')

# Test 1336
# --- translated method: test1336 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0)
string1 = StringUtils.remove(JObject(None, JClass("java.lang.String")), "")
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = None
string2 = "Array element "
stringArray1 = StringUtils.splitByWholeSeparatorPreserveAllTokens("}8O#^:4C", "2T|6[7z'Fi*e")
int0 = StringUtils.indexOfIgnoreCase(JObject("", JClass("CharSequence")), JObject("", JClass("CharSequence")))
string3 = "$^aKt$"
stringArray2 = StringUtils.splitByWholeSeparator("hzbX(", "$^aKt$", 0)
string4 = StringUtils.leftPad("hzbX(", 2174)
stringArray3 = StringUtils.splitByCharacterTypeCamelCase("Ms#/p]>a&$5M>N%W`[")
string5 = StringUtils.join((Object[]) stringArray3, "`mC>")

# Test 96
# --- translated method: test96 ---
charArray0 = new char[3]
charArray0[0] = 'o'
charArray0[1] = 'M'
charArray0[2] = 'H'
charBuffer0 = CharBuffer.wrap(charArray0)
boolean0 = StringUtils.isNumeric(charBuffer0)
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(5)
charBufferArray0[0] = charBuffer0
charBufferArray0[1] = charBuffer0
charBufferArray0[2] = charBuffer0
charArray1 = new char[6]
charArray1[0] = 'o'
charArray1[1] = 'M'
charArray1[2] = 'o'
charArray1[3] = 'M'
charArray1[4] = 'H'
charArray1[5] = 'H'
charBuffer1 = CharBuffer.wrap(charArray1)
charBufferArray0[3] = charBuffer1
charBuffer2 = charBuffer1.get(charArray0)
charBufferArray0[4] = charBuffer0
string0 = StringUtils.join(charBufferArray0)

# Test 42
# --- translated method: test42_dup1 ---
string0 = StringUtils.stripAccents("")
stringArray0 = StringUtils.splitPreserveAllTokens("", "")
string1 = StringUtils.substringBetween("", "", "")
boolean0 = StringUtils.isBlank("")
string2 = "Threshold must not be negative"
stringArray1 = StringUtils.splitByWholeSeparatorPreserveAllTokens("Threshold must not be negative", "Array element ")
int0 = StringUtils.indexOfIgnoreCase(JObject("Array element ", JClass("CharSequence")), JObject("Threshold must not be negative", JClass("CharSequence")))
stringArray2 = StringUtils.splitByWholeSeparator("Threshold must not be negative", "cCmtP507&L?sMJ0T5ws", (-1))
string3 = StringUtils.removeEnd("", "")
string4 = StringUtils.leftPad("`mC>", (-1))
string5 = "ej$Glt,2+dn?"
string6 = StringUtils.rightPad("ej$Glt,2+dn?", (-1), "hdItJ^B#f6%{N-1(_iq")
stringArray3 = StringUtils.splitByCharacterTypeCamelCase("hdItJ^B#f6%{N-1(_iq")
string7 = StringUtils.join((Object[]) stringArray2, "")

# Test 2
# --- translated method: test2 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0)

# Test 1093
# --- translated method: test1093 ---
string0 = "org.apache.commons.lang3.CharUtils"
string1 = "decompose"
string2 = StringUtils.remove("Search and Replace array lengths don't match: Search and Replace array lengths don't match: ", '/')
charSequenceArray0 = JArray(JClass("CharSequence"))(1)
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[2] = JObject("Search and Replace array lengths don't match: Search and Replace array lengths don't match: ", JClass("java.lang.Object"))
object0 = Object()
objectArray0[2] = object0
objectArray0[3] = JObject("_", JClass("java.lang.Object"))
objectArray0[4] = JObject("Search and Replace array lengths don't match: Search and Replace array lengths don't match: ", JClass("java.lang.Object"))
string3 = StringUtils.join(objectArray0)

# Test 1068
# --- translated method: test1068 ---
string0 = " is not"
string1 = StringUtils.normalizeSpace(" is not")
int0 = StringUtils.indexOf(JObject("is not", JClass("CharSequence")), (-2295), (-2295))
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject(" is not", JClass("java.lang.Object"))
string2 = StringUtils.join(objectArray0, '9', (-1), (-1))

# Test 1100
# --- translated method: test1100 ---
string0 = StringUtils.normalizeSpace(" is not")
int0 = StringUtils.indexOf(JObject("is not", JClass("CharSequence")), (-2295), (-2295))
objectArray0 = JArray(JClass("java.lang.Object"))(1)
string1 = StringUtils.join(objectArray0, '9', (-1), (-1))

# Test 1366
# --- translated method: test1366 ---
charArray0 = new char[3]
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join_original(objectArray0)
boolean0 = StringUtils.containsOnly(JObject("", JClass("CharSequence")), charArray0)
int0 = StringUtils.indexOf(JObject("", JClass("CharSequence")), JObject("", JClass("CharSequence")), (-649))
string1 = "org.apache.commons.lang3.exception.CloneFailedException"
string2 = StringUtils.center("[YMN", (-649), "")
vector0 = Vector()
string3 = StringUtils.join((Iterable<?>) vector0, "FD")

# Test 790
# --- translated method: test790 ---
int0 = 70
string0 = StringUtils.substring("~k|`-nLoJ|JMI", 70, 3)
boolean0 = StringUtils.containsWhitespace("")
int1 = StringUtils.length("")
boolean1 = StringUtils.endsWithIgnoreCase("", "~k|`-nLoJ|JMI")
string1 = StringUtils.substringAfterLast("~k|`-nLoJ|JMI", "")
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("~k|`-nLoJ|JMI", JClass("java.lang.Object"))
objectArray0[2] = JObject("~k|`-nLoJ|JMI", JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
objectArray0[4] = JObject("", JClass("java.lang.Object"))
objectArray0[5] = JObject("", JClass("java.lang.Object"))
string2 = StringUtils.join(objectArray0, "", 0, 3)

# Test 237
# --- translated method: test237 ---
charSequenceArray0 = JArray(JClass("CharSequence"))(6)
string0 = "V"
string1 = StringUtils.join((Object[]) charSequenceArray0, "V")

# Test 8
# --- translated method: test8 ---
string0 = StringUtils.removeStartIgnoreCase("!WA", "!WA")
boolean0 = StringUtils.isAllUpperCase("")
int0 = 1600
int1 = StringUtils.lastOrdinalIndexOf("", "!WA", 1600)
string1 = StringUtils.substring("!WA", (-1635), 1600)
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject("!WA", JClass("java.lang.Object"))
objectArray0[1] = JObject("", JClass("java.lang.Object"))
char0 = '_'
string2 = StringUtils.join(objectArray0, '_')

# Test 76
# --- translated method: test76_dup1 ---
vector0 = Vector(0, 0)
boolean0 = vector0.add(JObject(None, JClass("java.nio.CharBuffer")))
object0 = vector0.clone()
vector0.trimToSize()
string0 = StringUtils.join((Iterable<?>) vector0, "")

# Test 24
# --- translated method: test24 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0, '-')
string1 = ""
string2 = StringUtils.stripEnd("", "")
string3 = StringUtils.strip("")
stack0 = Stack()
iterator0 = stack0.iterator()
string4 = StringUtils.join(iterator0, '-')

# Test 14
# --- translated method: test14_dup2 ---
stringWriter0 = StringWriter()
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(stringWriter0, JClass("java.lang.Object"))
objectArray0[1] = JObject(stringWriter0, JClass("java.lang.Object"))
objectArray0[2] = JObject(stringWriter0, JClass("java.lang.Object"))
objectArray0[3] = JObject(stringWriter0, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, 'j')

# Test 2478
# --- translated method: test2478 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray1 = StringUtils.stripAll(stringArray0, stringArray0[0])
int0 = StringUtils.indexOfDifference((CharSequence[]) stringArray1)
string0 = StringUtils.join((Object[]) stringArray0)
stringArray2 = StringUtils.split("5> 0u^9SgSTC", 'U')
string1 = ""
string2 = StringUtils.join((Object[]) stringArray1, 'U')
locale_FilteringMode0 = Locale.FilteringMode.EXTENDED_FILTERING
object0 = Object()
object1 = Object()
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(2)
locale_FilteringModeArray0[1] = locale_FilteringMode0
string3 = StringUtils.join(locale_FilteringModeArray0)

# Test 2285
# --- translated method: test2285 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0)
string1 = StringUtils.center("", 0, '=')
string2 = StringUtils.replaceChars("-*|^BGE\tq", '0', '0')
string3 = "?yf9Sh4xPj7"
string4 = StringUtils.chop("?yf9Sh4xPj7")
boolean0 = StringUtils.isAlphanumericSpace("?yf9Sh4xPj")
boolean1 = StringUtils.contains(JObject("-*|^BGE\tq", JClass("CharSequence")), 0)
string5 = StringUtils.rightPad("", 0)
object0 = Object()
object1 = Object()
object2 = Object()
string6 = StringUtils.join(objectArray0, 'g')

# Test 2181
# --- translated method: test2181 ---
string0 = StringUtils.rightPad("", 0)
string1 = StringUtils.join((Object[]) None, "")
string2 = StringUtils.reverseDelimited("~hp%UkWtZN8v>V@q", 'I')
charSequenceArray0 = JArray(JClass("CharSequence"))(7)
charSequence0 = StringUtils.defaultIfEmpty(JObject("", JClass("CharSequence")), JObject("~hp%UkWtZN8v>V@q", JClass("CharSequence")))
charSequenceArray0[0] = JObject("~hp%UkWtZN8v>V@q", JClass("CharSequence"))
string3 = StringUtils.stripToNull("The Array must not be None")
object0 = Object()
object1 = Object()
object2 = Object()
string4 = StringUtils.join((Object[]) charSequenceArray0, JObject(None, JClass("java.lang.String")))
string5 = StringUtils.join((Object[]) None)

# Test 2150
# --- translated method: test2150 ---
string0 = "DNF;dHj*dF"
string1 = StringUtils.replaceChars(JObject(None, JClass("java.lang.String")), 'M', '0')
boolean0 = StringUtils.isAlphanumericSpace(JObject(None, JClass("CharSequence")))
string2 = StringUtils.rightPad("k`y^?u)4A$CB2", 0)
object0 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(9)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
object1 = Object()
objectArray0[3] = object1
objectArray0[4] = objectArray0[0]
objectArray0[5] = JObject("k`y^?u, JClass("java.lang.Object")))4A$CB2"
objectArray0[6] = JObject(None, JClass("java.lang.Object"))
objectArray0[7] = JObject("DNF, JClass("java.lang.Object"));dHj*dF"
objectArray0[8] = JObject(None, JClass("java.lang.Object"))
string3 = StringUtils.join(objectArray0, '0')

# Test 56
# --- translated method: test56 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0)

# Test 3233
# --- translated method: test3233 ---
string0 = ""
char0 = 'o'
objectArray0 = JArray(JClass("java.lang.Object"))(3)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("", JClass("java.lang.Object"))
objectArray0[2] = JObject("", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, 'o', (-1), (-1556))
locale_Category0 = Locale.Category.FORMAT
locale_Category1 = Locale.Category.FORMAT
locale_Category2 = Locale.Category.FORMAT
locale_CategoryArray0 = JArray(JClass("Category"))(5)
locale_CategoryArray0[0] = locale_Category2
locale_CategoryArray0[1] = locale_Category1
locale_CategoryArray0[2] = locale_Category0
locale_CategoryArray0[3] = locale_Category0
locale_CategoryArray0[4] = locale_Category2
string2 = StringUtils.join(locale_CategoryArray0)

# Test 1437
# --- translated method: test1437 ---
string0 = StringUtils.stripToNull("")
objectArray0 = JArray(JClass("java.lang.Object"))(9)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("", JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
objectArray0[4] = JObject("", JClass("java.lang.Object"))
objectArray0[5] = JObject("", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, "")

# Test 1127
# --- translated method: test1127 ---
string0 = StringUtils.capitalize("!uu-cd1[o\"8Ifp/m")
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(1)
locale_FilteringMode0 = Locale.FilteringMode.MAP_EXTENDED_RANGES
locale_FilteringModeArray0[0] = locale_FilteringMode0
string1 = StringUtils.join(locale_FilteringModeArray0)

# Test 1022
# --- translated method: test1022 ---
objectArray0 = JArray(JClass("java.lang.Object"))(7)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[1] = object3
object4 = Object()
objectArray0[4] = object4
object5 = Object()
objectArray0[5] = object5
object6 = Object()
objectArray0[6] = object6
string0 = StringUtils.join(objectArray0, "Mw:%&^^?4")
string1 = StringUtils.join(objectArray0)

# Test 1634
# --- translated method: test1634 ---
string0 = StringUtils.substringAfterLast("sun.text.Normalizer", "'m^-IfN*")
int0 = StringUtils.lastIndexOf(JObject("", JClass("CharSequence")), (-6))
stringArray0 = StringUtils.splitByCharacterType("")
string1 = StringUtils.left(JObject(None, JClass("java.lang.String")), (-1))
string2 = StringUtils.chomp("PoDJ[y+CB1f*czRIru")
boolean0 = StringUtils.startsWithIgnoreCase("sun.text.Normalizer", "PoDJ[y+CB1f*czRIru")
boolean1 = StringUtils.isEmpty("'m^-IfN*")
string3 = StringUtils.join((Object[]) stringArray0)

# Test 1344
# --- translated method: test1344 ---
string0 = StringUtils.substringAfterLast("sun.text.Normalizer", "'m^-IfN*")
int0 = StringUtils.lastIndexOf(JObject("", JClass("CharSequence")), (-6))
stringArray0 = StringUtils.splitByCharacterType("")
string1 = StringUtils.left(JObject(None, JClass("java.lang.String")), (-1))
string2 = "PoDJ[y+CB1f*czRIru"
string3 = StringUtils.chomp("PoDJ[y+CB1f*czRIru")
boolean0 = StringUtils.startsWithIgnoreCase("sun.text.Normalizer", "PoDJ[y+CB1f*czRIru")
boolean1 = StringUtils.isAlpha("PoDJ[y+CB1f*czRIru")
boolean2 = StringUtils.isEmpty("'m^-IfN*")
string4 = StringUtils.join((Object[]) stringArray0)

# Test 1166
# --- translated method: test1166 ---
charSequenceArray0 = JArray(JClass("CharSequence"))(6)
string0 = StringUtils.rightPad("^X.tU)Y-;IPv~y'M", 0, '!')
string1 = StringUtils.strip("^X.tU)Y-;IPv~y'M")
charSequenceArray0[1] = JObject("^X.tU, JClass("CharSequence")))Y-;IPv~y'M"
class0 = JClass("java.lang.Object")
serviceLoader0 = ServiceLoader.load(class0)
iterator0 = serviceLoader0.iterator()
string2 = StringUtils.join(iterator0, "^X.tU)Y-;IPv~y'M")
charSequenceArray0[2] = JObject("", JClass("CharSequence"))
string3 = StringUtils.stripToEmpty("")
charSequenceArray0[3] = JObject("", JClass("CharSequence"))
objectArray0 = JArray(JClass("java.lang.Object"))(8)
objectArray0[0] = JObject(class0, JClass("java.lang.Object"))
object0 = Object()
object1 = Object()
string4 = StringUtils.join(objectArray0, "")
string5 = StringUtils.join((Object[]) charSequenceArray0)

# Test 76
# --- translated method: test76_dup2 ---
objectArray0 = JArray(JClass("java.lang.Object"))(1)
object0 = Object()
objectArray0[0] = object0
string0 = StringUtils.join(objectArray0, JObject(None, JClass("java.lang.String")))

# Test 1666
# --- translated method: test1666 ---
stringArray0 = StringUtils.split("", 'J')
string0 = StringUtils.mid("", 0, 0)
boolean0 = StringUtils.isNotBlank("")
string1 = "toC%ltLr&?p^)fizoZqDtU|XV"
stringArray1 = StringUtils.split("", "toC%ltLr&?p^)fizoZqDtU|XV")
string2 = StringUtils.deleteWhitespace("A%etN/ZO4IM@m7h{4")
string3 = StringUtils.swapCase(" in an array of ")
boolean1 = StringUtils.contains(JObject(" IN AN ARRAY OF ", JClass("CharSequence")), JObject("A%etN/ZO4IM@m7h{4", JClass("CharSequence")))
string4 = StringUtils.join_original((Object[]) stringArray0)
stack0 = Stack()
arrayDeque0 = ArrayDeque()
stack1 = Stack()
hashSet0 = HashSet()
# Undeclared exception: java.lang.IndexOutOfBoundsException
# no message in exception (getMessage() returned null)
CharBuffer.wrap(JObject("", JClass("CharSequence")), 9998, 194)
} catch(Throwable t) {
verifyOracleException(t)

# Test 68
# --- translated method: test68 ---
string0 = StringUtils.trimToEmpty("")
string1 = StringUtils.capitalize("")
string2 = "\\u00"
string3 = StringUtils.replaceOnce("", string2, "")
string4 = StringUtils.substringBetween("Cannot store ", string2)
string5 = StringUtils.substringBefore("VoPK", "")
string6 = StringUtils.capitalize("Cannot store ")
string7 = StringUtils.trimToEmpty("")
string8 = StringUtils.upperCase("")
stringArray0 = StringUtils.split("", "", 1002)
string9 = StringUtils.join((Object[]) stringArray0, " ")
string10 = StringUtils.rightPad("", 0, "")
string11 = StringUtils.right("", (-1357))
string12 = StringUtils.substringBetween(string2, " SX,}X++gM", "")
string13 = StringUtils.join((Object[]) stringArray0, 'z')

# Test 66
# --- translated method: test66 ---
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(4)
locale_FilteringMode0 = Locale.FilteringMode.EXTENDED_FILTERING
locale_FilteringModeArray0[0] = locale_FilteringMode0
locale_FilteringMode1 = Locale.FilteringMode.REJECT_EXTENDED_RANGES
locale_FilteringModeArray0[1] = locale_FilteringMode1
locale_FilteringMode2 = Locale.FilteringMode.EXTENDED_FILTERING
locale_FilteringModeArray0[2] = locale_FilteringMode2
locale_FilteringMode3 = Locale.FilteringMode.EXTENDED_FILTERING
locale_FilteringModeArray0[3] = locale_FilteringMode3
string0 = StringUtils.join(locale_FilteringModeArray0)

# Test 1009
# --- translated method: test1009 ---
charSequenceArray0 = JArray(JClass("CharSequence"))(3)
string0 = StringUtils.removeEnd("IllegalAccessException occurred", "IllegalAccessException occurred")
charSequenceArray0[0] = JObject("", JClass("CharSequence"))
locale_CategoryArray0 = JArray(JClass("Category"))(5)
locale_Category0 = Locale.Category.DISPLAY
locale_CategoryArray0[0] = locale_Category0
locale_Category1 = Locale.Category.DISPLAY
locale_CategoryArray0[1] = locale_Category1
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "sun.text.Normalizer", 0)
string1 = StringUtils.repeat("sun.text.Normalizer", "IllegalAccessException occurred", 0)
boolean0 = StringUtils.endsWithAny("", charSequenceArray0)
string2 = StringUtils.stripAccents("sun.text.Normalizer")
string3 = StringUtils.join((Object[]) stringArray0, "sun.text.Normalizer")

# Test 961
# --- translated method: test961 ---
string0 = "lGF%)7:K7\\&$h+%"
string1 = StringUtils.chop("lGF%)7:K7&$h+%")
string2 = StringUtils.rightPad("Jrm3V0=wKIM}G", 16, 'w')
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("lGF%, JClass("java.lang.Object")))7:K7&$h+"
string3 = ""
string4 = StringUtils.join(objectArray0, "")
string5 = StringUtils.join(objectArray0, 'z')

# Test 66
# --- translated method: test66_dup1 ---
string0 = StringUtils.chop("lGF%)7:K7&$h+%")
string1 = StringUtils.rightPad("Jrm3V0=wKIM}G", 16, 'w')
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("lGF%, JClass("java.lang.Object")))7:K7&$h+"
string2 = ""
string3 = StringUtils.join(objectArray0, "")
string4 = StringUtils.join(objectArray0, 'z')

# Test 28
# --- translated method: test28_dup1 ---
stringUtils0 = StringUtils()
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0, 'O')

# Test 1285
# --- translated method: test1285_dup1 ---
objectArray0 = JArray(JClass("java.lang.Object"))(2)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
object2 = Object()
string0 = StringUtils.join(objectArray0, 'c')

# Test 52
# --- translated method: test52_dup2 ---
string0 = StringUtils.chop("")
string1 = ""
string2 = ", '"
string3 = StringUtils.removeStart("", ", '")
int0 = StringUtils.ordinalIndexOf("", "", 0)
char0 = 'v'
string4 = StringUtils.reverseDelimited("", 'v')
int1 = StringUtils.indexOf(JObject(", JClass("CharSequence")), '", JObject("", JClass("CharSequence")))
boolean0 = StringUtils.startsWithIgnoreCase("", "")
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject(", JClass("java.lang.Object")), '"
objectArray0[1] = JObject("", JClass("java.lang.Object"))
objectArray0[2] = JObject("", JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
objectArray0[4] = JObject("", JClass("java.lang.Object"))
object0 = Object()
objectArray0[5] = object0
string5 = StringUtils.join(objectArray0, 'v')

# Test 76
# --- translated method: test76_dup3 ---
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(1)
locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING
locale_FilteringModeArray0[0] = locale_FilteringMode0
string0 = StringUtils.join(locale_FilteringModeArray0)

# Test 1227
# --- translated method: test1227 ---
string0 = "_*C%."
string1 = StringUtils.abbreviateMiddle("clone", "_*C%.", 2085)
string2 = StringUtils.chomp("_*C%.")
boolean0 = StringUtils.isAlphaSpace("_*C%.")
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(0)
string3 = StringUtils.join_original(charBufferArray0)
boolean1 = StringUtils.isNumericSpace("_*C%.")
string4 = StringUtils.join((Object[]) charBufferArray0)

# Test 2
# --- translated method: test2_dup1 ---
objectArray0 = JArray(JClass("java.lang.Object"))(1)
object0 = Object()
objectArray0[0] = object0
string0 = StringUtils.join(objectArray0, '&')

# Test 2263
# --- translated method: test2263 ---
string0 = StringUtils.substringBeforeLast("", "")
string1 = StringUtils.abbreviateMiddle("TimeToLive of ", "", (-1878))
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[1] = JObject("TimeToLive of ", JClass("java.lang.Object"))
objectArray0[2] = JObject("TimeToLive of ", JClass("java.lang.Object"))
string2 = StringUtils.join(objectArray0, 'd')
string3 = StringUtils.join(objectArray0, JObject(None, JClass("java.lang.String")), (-1878), (-1878))
string4 = StringUtils.join(objectArray0, '#')
charBuffer0 = CharBuffer.wrap(JObject("", JClass("CharSequence")))
string5 = StringUtils.join(objectArray0, "TimeToLive of ")

# Test 1833
# --- translated method: test1833 ---
stringArray0 = StringUtils.splitByWholeSeparator("d6mIg@(;diAg+|AL", "d6mIg@(;diAg+|AL")
string0 = StringUtils.deleteWhitespace("78=-")
string1 = StringUtils.join((Object[]) stringArray0, "78=-", (-131), (-3584))
string2 = StringUtils.repeat("d6mIg@(;diAg+|AL", "d6mIg@(;diAg+|AL", (-298))
string3 = StringUtils.replaceEachRepeatedly("org.apache.commons.lang3.CharSequenceUtilsThe Character must not be None", stringArray0, stringArray0)
string4 = StringUtils.removeStart("", " 8H`zeghhW")
string5 = StringUtils.deleteWhitespace("org.apache.commons.lang3.CharSequenceUtilsThe Character must not be None")
boolean0 = StringUtils.equalsIgnoreCase("", "org.apache.commons.lang3.CharSequenceUtilsThe Character must not be None")
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("Array and element cannot bothsbe nullK^C@.|j", JClass("java.lang.Object"))
string6 = "K\"y#"
string7 = StringUtils.join(objectArray0, "K\"y#")

# Test 1333
# --- translated method: test1333 ---
string0 = "d6mIg@(;diAg+|AL"
stringArray0 = StringUtils.splitByWholeSeparator("d6mIg@(;diAg+|AL", "d6mIg@(;diAg+|AL")
string1 = StringUtils.deleteWhitespace("78=-")
string2 = StringUtils.join((Object[]) stringArray0, "78=-", (-131), (-3584))
string3 = StringUtils.repeat("d6mIg@(;diAg+|AL", "d6mIg@(;diAg+|AL", (-298))
string4 = StringUtils.replaceEachRepeatedly("org.apache.commons.lang3.CharSequenceUtilsThe Character must not be None", stringArray0, stringArray0)
string5 = StringUtils.removeStart("", " 8H`zeghhW")
string6 = StringUtils.deleteWhitespace("org.apache.commons.lang3.CharSequenceUtilsThe Character must not be None")
boolean0 = StringUtils.equalsIgnoreCase("", "org.apache.commons.lang3.CharSequenceUtilsThe Character must not be None")
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("Array and element cannot bothsbe nullK^C@.|j", JClass("java.lang.Object"))
string7 = StringUtils.join(objectArray0, "K\"y#")

# Test 1261
# --- translated method: test1261 ---
charSequenceArray0 = JArray(JClass("CharSequence"))(2)
charSequenceArray0[0] = None
charSequenceArray0[1] = None
int0 = StringUtils.indexOfAny(JObject(None, JClass("CharSequence")), charSequenceArray0)
string0 = "s\"N,"
boolean0 = StringUtils.containsOnly(charSequenceArray0[1], "s\"N,")
string1 = "The character "
string2 = StringUtils.substringAfter("s\"N,", "The character ")
char0 = 'a'
string3 = StringUtils.join((Object[]) charSequenceArray0, 'a')

# Test 986
# --- translated method: test986 ---
charSequenceArray0 = JArray(JClass("CharSequence"))(2)
charSequenceArray0[0] = None
charSequenceArray0[1] = None
int0 = StringUtils.indexOfAny(JObject(None, JClass("CharSequence")), charSequenceArray0)
boolean0 = StringUtils.containsOnly(charSequenceArray0[1], "s\"N,")
string0 = StringUtils.substringAfter("s\"N,", "The character ")
char0 = 'a'
string1 = StringUtils.join((Object[]) charSequenceArray0, 'a')

# Test 435
# --- translated method: test435 ---
string0 = StringUtils.repeat("9_+b<!\"]1|", "C", 0)
string1 = StringUtils.substringAfter("?l%Xp", "w2veBF=Ws\"Jb")
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string2 = StringUtils.join(objectArray0, "5CtM/;")

# Test 1260
# --- translated method: test1260 ---
string0 = ""
string1 = StringUtils.swapCase("")
object0 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(3)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = object0
objectArray0[2] = JObject("", JClass("java.lang.Object"))
string2 = StringUtils.join(objectArray0, 'O')

# Test 484
# --- translated method: test484 ---
charSequenceArray0 = JArray(JClass("CharSequence"))(2)
charSequenceArray0[0] = None
charSequenceArray0[1] = None
int0 = StringUtils.indexOfAny(JObject(None, JClass("CharSequence")), charSequenceArray0)
boolean0 = StringUtils.containsOnly(charSequenceArray0[1], "s\"N,")
string0 = StringUtils.substringAfter("s\"N,", "The character ")
string1 = StringUtils.join((Object[]) charSequenceArray0, 'a')

# Test 40
# --- translated method: test40 ---
string0 = StringUtils.capitalize("8:q[")
charArray0 = new char[0]
int0 = StringUtils.indexOfAny(JObject("8:q[", JClass("CharSequence")), charArray0)
string1 = StringUtils.substringBetween("5CtM/;", "The Character must not be None", "5CtM/;")
string2 = StringUtils.strip("The Character must not be None")
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("The Character must not be None", "sun.text.Normalizer", (-1))
int1 = StringUtils.indexOf(JObject("The Character must not be None", JClass("CharSequence")), JObject("8:q[", JClass("CharSequence")))
string3 = StringUtils.normalizeSpace("The Character must not be None")
string4 = StringUtils.difference("The Character must not be None", "The Character must not be None")
string5 = StringUtils.substringAfter(JObject(None, JClass("java.lang.String")), "sun.text.Normalizer")
string6 = StringUtils.join((Object[]) stringArray0, "5CtM/;")
boolean0 = StringUtils.equals(JObject("8:q[", JClass("CharSequence")), JObject(None, JClass("CharSequence")))
string7 = StringUtils.chomp("5CtM/;", "The Character must not be None")
string8 = StringUtils.join((Object[]) stringArray0)

# Test 2054
# --- translated method: test2054 ---
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object1
object4 = Object()
objectArray0[4] = object4
object5 = Object()
string0 = StringUtils.join(objectArray0, "Index: ", 1443, (-1772))
class0 = Locale.JClass("FilteringMode")
serviceLoader0 = ServiceLoader.load(class0)
iterator0 = serviceLoader0.iterator()
string1 = StringUtils.join(iterator0, "Index: ")

# Test 1212
# --- translated method: test1212 ---
objectArray0 = JArray(JClass("java.lang.Object"))(2)
string0 = StringUtils.join(objectArray0, "m#jCJ|?+<[M`b]?m.n#")

# Test 1455
# --- translated method: test1455 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0)

# Test 741
# --- translated method: test741 ---
hashSet0 = HashSet()
objectArray0 = JArray(JClass("java.lang.Object"))(2)
string0 = "&;T1V)Sx=43FQ<F^.n"
string1 = StringUtils.substringBetween("&=", "&;T1V)Sx=43FQ<F^.n")
string2 = "]~R[N\\'tH?+`BRg|c)="
string3 = StringUtils.stripToNull("]~R[N'tH?+`BRg|c)=")
string4 = StringUtils.join(objectArray0)

# Test 14
# --- translated method: test14_dup3 ---
hashSet0 = HashSet()
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject(hashSet0, JClass("java.lang.Object"))
objectArray0[1] = JObject(hashSet0, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, "m#jCJ|?+<[M`b]?m.n#")

# Test 54
# --- translated method: test54 ---
objectArray0 = JArray(JClass("java.lang.Object"))(1)
object0 = Object()
objectArray0[0] = object0
string0 = StringUtils.join(objectArray0)

# Test 1785
# --- translated method: test1785 ---
string0 = StringUtils.substringBefore(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
charSequenceArray0 = JArray(JClass("CharSequence"))(6)
charSequenceArray0[0] = JObject(None, JClass("CharSequence"))
charSequenceArray0[2] = JObject(None, JClass("CharSequence"))
charSequenceArray0[3] = JObject(None, JClass("CharSequence"))
charSequenceArray0[4] = JObject(None, JClass("CharSequence"))
charSequenceArray0[5] = JObject(None, JClass("CharSequence"))
int0 = StringUtils.lastIndexOfAny(JObject(None, JClass("CharSequence")), charSequenceArray0)
string1 = StringUtils.replaceChars(JObject(None, JClass("java.lang.String")), '', 'e')
string2 = StringUtils.join((Object[]) charSequenceArray0, JObject(None, JClass("java.lang.String")))
stringArray0 = StringUtils.substringsBetween("S", "tkkZ69@z9LwPu", "...")
string3 = StringUtils.join((Object[]) charSequenceArray0, '')
string4 = "Exception cloning Cloneable type "
string5 = StringUtils.replaceChars("Exception cloning Cloneable type ", 'e', 't')
charArray0 = new char[6]
charArray0[0] = ''
charArray0[1] = ''
charArray0[2] = 'e'
charArray0[3] = ''
string6 = StringUtils.join((Object[]) charSequenceArray0, 'e')

# Test 1286
# --- translated method: test1286 ---
string0 = StringUtils.rightPad("NFD", (-1904), 'G')
int0 = StringUtils.ordinalIndexOf("NFD", "NFD", 2374)
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("NFD", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, "NFD", (-1904), (-1904))
boolean0 = StringUtils.isWhitespace("NFD")
boolean1 = StringUtils.endsWith(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
string2 = StringUtils.substringBefore("NFD", "")
boolean2 = StringUtils.isNumericSpace("")
string3 = StringUtils.stripToEmpty("")
boolean3 = StringUtils.isNumeric("wJ@rb]$lna")
stringArray0 = StringUtils.splitByWholeSeparator("49nPy'J", "NFD")
string4 = StringUtils.join((Object[]) stringArray0, "", 1352, 2)

# Test 1229
# --- translated method: test1229 ---
string0 = StringUtils.chomp("")
locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES
locale_FilteringMode1 = Locale.FilteringMode.MAP_EXTENDED_RANGES
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(3)
locale_FilteringModeArray0[0] = locale_FilteringMode0
locale_FilteringModeArray0[1] = locale_FilteringMode1
locale_FilteringModeArray0[2] = locale_FilteringMode1
string1 = StringUtils.join(locale_FilteringModeArray0)

# Test 702
# --- translated method: test702 ---
string0 = StringUtils.substringBefore(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
charSequenceArray0 = JArray(JClass("CharSequence"))(6)
charSequenceArray0[0] = JObject(None, JClass("CharSequence"))
charSequenceArray0[2] = JObject(None, JClass("CharSequence"))
charSequenceArray0[3] = JObject(None, JClass("CharSequence"))
charSequenceArray0[4] = JObject(None, JClass("CharSequence"))
charSequenceArray0[5] = JObject(None, JClass("CharSequence"))
int0 = StringUtils.lastIndexOfAny(JObject(None, JClass("CharSequence")), charSequenceArray0)
string1 = StringUtils.replaceChars(JObject(None, JClass("java.lang.String")), '', 'e')
string2 = StringUtils.join((Object[]) charSequenceArray0, JObject(None, JClass("java.lang.String")))
stringArray0 = StringUtils.substringsBetween("S", "tkkZ69@z9LwPu", "...")
string3 = StringUtils.join((Object[]) charSequenceArray0, '')

# Test 20
# --- translated method: test20 ---
string0 = StringUtils.rightPad("NFD", (-1904), 'G')
int0 = StringUtils.ordinalIndexOf("NFD", "NFD", 2374)
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("NFD", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, "NFD", (-1904), (-1904))
boolean0 = StringUtils.isWhitespace("NFD")
charSequence0 = None
boolean1 = StringUtils.endsWith(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
stack0 = Stack()
string2 = StringUtils.join((Iterable<?>) stack0, "NFD")

# Test 2580
# --- translated method: test2580 ---
objectArray0 = JArray(JClass("java.lang.Object"))(4)
object0 = Object()
objectArray0[2] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
string0 = StringUtils.join(objectArray0, 'W')
string1 = StringUtils.stripToEmpty("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW")
int0 = StringUtils.ordinalIndexOf("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW", "Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW", 36)
string2 = StringUtils.stripEnd("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW", JObject(None, JClass("java.lang.String")))
boolean0 = StringUtils.isBlank("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW")
string3 = StringUtils.difference("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW", JObject(None, JClass("java.lang.String")))
string4 = StringUtils.swapCase(JObject(None, JClass("java.lang.String")))
string5 = StringUtils.join(objectArray0, 'S', (-1), (-1))

# Test 495
# --- translated method: test495 ---
string0 = ""
string1 = StringUtils.substringBetween(JObject(None, JClass("java.lang.String")), "", "8qqKbaxP'8N")
string2 = StringUtils.replaceChars("8qqKbaxP'8N", '!', '!')
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
objectArray0[4] = JObject(None, JClass("java.lang.Object"))
objectArray0[5] = JObject(None, JClass("java.lang.Object"))
string3 = StringUtils.join(objectArray0, "")
boolean0 = StringUtils.isNumeric(JObject(None, JClass("CharSequence")))
string4 = StringUtils.reverseDelimited("", '!')
stringArray0 = StringUtils.substringsBetween("", "", "8qqKbaxP'8N")
string5 = StringUtils.join((Iterator<?>) None, '\\')
string6 = "i\\|8nlR"
string7 = StringUtils.join((Object[]) None, '!', 1185, (-215))

# Test 38
# --- translated method: test38_dup2 ---
string0 = None
string1 = ""
string2 = StringUtils.substringBetween(JObject(None, JClass("java.lang.String")), "", "8qqKbaxP'8N")
string3 = StringUtils.replaceChars("8qqKbaxP'8N", '!', '!')
string4 = StringUtils.join((Iterator<?>) None, '!')
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
objectArray0[4] = JObject(None, JClass("java.lang.Object"))
objectArray0[5] = JObject(None, JClass("java.lang.Object"))
string5 = StringUtils.join(objectArray0, "")
boolean0 = StringUtils.isNumeric(JObject(None, JClass("CharSequence")))
string6 = StringUtils.reverseDelimited("", '!')
stringArray0 = StringUtils.substringsBetween("", "", "8qqKbaxP'8N")
string7 = StringUtils.join((Iterator<?>) None, '\\')

# Test 16
# --- translated method: test16 ---
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "The String must not be empty"
string0 = "Qy45DRNNRU*i"
stringArray0[1] = "Qy45DRNNRU*i"
stringArray1 = StringUtils.stripAll(stringArray0, "The String must not be empty")
boolean0 = StringUtils.startsWithAny("Qy45DRNNRU*i", stringArray1)
stringArray2 = StringUtils.splitByCharacterTypeCamelCase("")
string1 = StringUtils.trimToEmpty("The String must not be empty")
string2 = StringUtils.chop("")
int0 = StringUtils.countMatches("The String must not be empty", "The String must not be empty")
string3 = "#+bV"
string4 = StringUtils.join((Object[]) stringArray1, "#+bV", 1, 1)
string5 = StringUtils.substringBetween("#+bV", "The String must not be empty", "The String must not be empty")
string6 = StringUtils.rightPad("", 1, "InvocationTargetException occurred")
stringArray3 = StringUtils.splitByWholeSeparator("Array and element cannot both be None", "VX|2")
boolean1 = StringUtils.startsWithIgnoreCase("#+bV", "Qy45DRNNRU*i")
boolean2 = StringUtils.isAllLowerCase("Array and element cannot both be None")
treeSet0 = TreeSet()
string7 = StringUtils.join((Iterable<?>) treeSet0, "I")

# Test 1981
# --- translated method: test1981 ---
treeSet0 = TreeSet()
locale_Category0 = Locale.Category.DISPLAY
sortedSet0 = treeSet0.tailSet(locale_Category0)
string0 = StringUtils.join((Iterable<?>) sortedSet0, "Cannot store ")
object0 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject(treeSet0, JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0)

# Test 2259
# --- translated method: test2259 ---
string0 = StringUtils.trim("VDvpCt'kl#")
int0 = StringUtils.indexOfAnyBut(JObject("VDvpCt'kl#", JClass("CharSequence")), JObject("VDvpCt'kl#", JClass("CharSequence")))
stringArray0 = StringUtils.splitByCharacterType("VDvpCt'kl#")
string1 = StringUtils.join((Object[]) stringArray0)
charSequence0 = None
boolean0 = StringUtils.containsIgnoreCase("VDvpCt'kl#", JObject(None, JClass("CharSequence")))
string2 = StringUtils.substringBetween("n-&", "n-&")
string3 = StringUtils.deleteWhitespace("VDvpCt'kl#")
string4 = StringUtils.join((Object[]) stringArray0, "VDvpCt'kl#", 2, 2)

# Test 20
# --- translated method: test20_dup1 ---
string0 = StringUtils.strip("", "")
boolean0 = StringUtils.startsWith("", "")
boolean1 = StringUtils.endsWithIgnoreCase("", "")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("")
int0 = StringUtils.lastIndexOf(JObject("", JClass("CharSequence")), (-419), (-1290))
string1 = StringUtils.removeStart("Minimum abbreviation width is 4", "")
boolean2 = StringUtils.isAlpha("")
string2 = StringUtils.stripAccents("Cannot store ")
string3 = StringUtils.substringBetween("nSvtq$u)*P.GD]-lv4Q", "Minimum abbreviation width is 4")
boolean3 = StringUtils.equalsIgnoreCase("nSvtq$u)*P.GD]-lv4Q", "")
string4 = StringUtils.chop("")
string5 = StringUtils.chomp("nSvtq$u)*P.GD]-lv4Q")
string6 = StringUtils.join((Object[]) stringArray0, 'V')

# Test 1248
# --- translated method: test1248 ---
string0 = "Minimum abbreviation width is 4"
objectArray0 = JArray(JClass("java.lang.Object"))(3)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, "_=MK")
char0 = 'J'
string2 = StringUtils.reverseDelimited(JObject(None, JClass("java.lang.String")), 'J')
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(1)
charBuffer0 = CharBuffer.wrap(JObject("_=MK", JClass("CharSequence")))
charBufferArray0[0] = charBuffer0
string3 = StringUtils.join(charBufferArray0)

# Test 2430
# --- translated method: test2430 ---
stringArray0 = StringUtils.splitByCharacterType("Minimum abbreviation width is 4")
string0 = StringUtils.join((Object[]) stringArray0, JObject(None, JClass("java.lang.String")))
string1 = StringUtils.reverseDelimited("Minimum abbreviation width is 4", 'J')
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(0)
string2 = StringUtils.join(charBufferArray0)
object0 = Object()
object1 = Object()
object2 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(8)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = object0
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject("Minimum abbreviation width is 4", JClass("java.lang.Object"))
objectArray0[4] = JObject(None, JClass("java.lang.Object"))
objectArray0[5] = JObject(None, JClass("java.lang.Object"))
objectArray0[6] = object0
objectArray0[7] = JObject("Minimum abbreviation width is 4", JClass("java.lang.Object"))
string3 = StringUtils.join(objectArray0, "Exception cloning Cloneable type ")

# Test 1983
# --- translated method: test1983 ---
stringArray0 = StringUtils.splitByCharacterType("Minimum abbreviation width is 4")
string0 = StringUtils.join((Object[]) stringArray0, JObject(None, JClass("java.lang.String")))
string1 = StringUtils.reverseDelimited("Minimum abbreviation width is 4", 'J')
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(0)
string2 = StringUtils.join(charBufferArray0)
object0 = Object()
object1 = Object()
object2 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(8)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = object0
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject("Minimum abbreviation width is 4", JClass("java.lang.Object"))
objectArray0[4] = JObject(None, JClass("java.lang.Object"))
objectArray0[5] = JObject(None, JClass("java.lang.Object"))
string3 = StringUtils.leftPad(JObject(None, JClass("java.lang.String")), 2, 'J')
int0 = StringUtils.lastIndexOf(JObject("Minimum abbreviation width is 4", JClass("CharSequence")), JObject(None, JClass("CharSequence")), 4)
string4 = StringUtils.join(objectArray0, 'J', 4, (-1))

# Test 2029
# --- translated method: test2029 ---
stringArray0 = StringUtils.splitByCharacterType("Minimum abbreviation width is 4")
string0 = StringUtils.join((Object[]) stringArray0, JObject(None, JClass("java.lang.String")))
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(0)
string1 = StringUtils.join(charBufferArray0)
string2 = "\\u"
string3 = StringUtils.upperCase(string2)
string4 = StringUtils.replaceChars("p{InCombiningDiacriticalMarks}+", "U", string2)
string5 = None
string6 = StringUtils.removeEnd("Minimum abbreviation width is 4", JObject(None, JClass("java.lang.String")))
string7 = StringUtils.join((Object[]) stringArray0, '9')
