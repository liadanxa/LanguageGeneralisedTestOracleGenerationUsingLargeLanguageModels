# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_20\FailingTests.java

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

# Test 2138
# --- translated method: test2138 ---
string0 = "RfV4s"
string1 = StringUtils.reverseDelimited("RfV4s", 'e')
int0 = StringUtils.indexOfDifference(JObject("RfV4s", JClass("CharSequence")), JObject("RfV4s", JClass("CharSequence")))
int1 = StringUtils.indexOfAnyBut(JObject("RfV4s", JClass("CharSequence")), JObject("RfV4s", JClass("CharSequence")))
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[1] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[2] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[3] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[4] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[5] = JObject("RfV4s", JClass("java.lang.Object"))
object0 = Object()
objectArray0[6] = object0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "q&uA-16|,", 65, 8192)

# Test 2144
# --- translated method: test2144 ---
objectArray0 = JArray(JClass("java.lang.Object"))(3)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
string0 = StringUtils.join(objectArray0, "p>/*<y7BEky1u", 2948, 2948)
boolean0 = StringUtils.containsNone(JObject(" 4e .eQ", JClass("CharSequence")), "")
int0 = 0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "", 0, 2948)

# Test 1582
# --- translated method: test1582 ---
objectArray0 = JArray(JClass("java.lang.Object"))(3)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
string0 = StringUtils.join(objectArray0, "p>/*<y7BEky1u", 2948, 2948)
string1 = StringUtils.join(objectArray0, '8', 0, (-1621))
string2 = StringUtils.substringBeforeLast("i4<g!d4VesJ'iv", "+MWB!X#b#MgD) Im{}")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "=ot-m'@_OQUBZ6j(&", (-1621), 2948)

# Test 973
# --- translated method: test973 ---
string0 = StringUtils.reverseDelimited("RfV4s", 'e')
int0 = StringUtils.indexOfDifference(JObject("RfV4s", JClass("CharSequence")), JObject("RfV4s", JClass("CharSequence")))
int1 = StringUtils.indexOfAnyBut(JObject("RfV4s", JClass("CharSequence")), JObject("RfV4s", JClass("CharSequence")))
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[1] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[2] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[3] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[4] = JObject("RfV4s", JClass("java.lang.Object"))
objectArray0[5] = JObject("RfV4s", JClass("java.lang.Object"))
object0 = Object()
objectArray0[6] = object0
string1 = "q&uA-16|,"
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "q&uA-16|,", 65, 8192)

# Test 1883
# --- translated method: test1883 ---
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
char0 = ''
string0 = None
string1 = StringUtils.leftPad(JObject(None, JClass("java.lang.String")), (-2841), '')
char1 = ''
char2 = 'L'
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, 'L', 1, JInt(''))

# Test 1837
# --- translated method: test1837 ---
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
string0 = StringUtils.leftPad(JObject(None, JClass("java.lang.String")), (-2841), '')
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, 'L', 1, 11)

# Test 2392
# --- translated method: test2392 ---
objectArray0 = JArray(JClass("java.lang.Object"))(3)
string0 = "sun.text.Normalizer"
string1 = StringUtils.strip("sun.text.Normalizer")
boolean0 = StringUtils.endsWith("sun.text.Normalizer", "sun.text.Normalizer")
int0 = StringUtils.indexOfDifference(JObject("sun.text.Normalizer", JClass("CharSequence")), JObject("sun.text.Normalizer", JClass("CharSequence")))
object0 = Object()
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "sun.text.Normalizer is not available", (-1), 16)

# Test 1420
# --- translated method: test1420 ---
string0 = StringUtils.reverseDelimited("RfV4s", 'e')
int0 = StringUtils.indexOfDifference(JObject("RfV4s", JClass("CharSequence")), JObject("RfV4s", JClass("CharSequence")))
objectArray0 = JArray(JClass("java.lang.Object"))(3)
object0 = Object()
string1 = StringUtils.join(objectArray0, "RfV4s", (-1), (-1))
boolean0 = StringUtils.containsNone(JObject(" 4e .eQ", JClass("CharSequence")), " 4e .eQ")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, " 4e .eQ", (-1), 2822)

# Test 1358
# --- translated method: test1358 ---
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
string0 = None
string1 = StringUtils.leftPad(JObject(None, JClass("java.lang.String")), (-2841), '')
char0 = ''
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, 'L', 1, 11)

# Test 1161
# --- translated method: test1161 ---
string0 = StringUtils.strip("0|eQ6_oAh{38")
stringArray0 = StringUtils.split("")
string1 = StringUtils.join((Object[]) stringArray0)
string2 = StringUtils.center("b<iB/EHsjb<iB/EHsj", (-957), ']')
linkedList0 = LinkedList()
# Undeclared exception: java.lang.IndexOutOfBoundsException
# Index: -957, Size: 0
linkedList0.listIterator((-957))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1081
# --- translated method: test1081 ---
treeSet0 = TreeSet()
boolean0 = treeSet0.isEmpty()
linkedHashSet0 = LinkedHashSet(treeSet0)
char0 = ''
objectArray0 = JArray(JClass("java.lang.Object"))(0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '', (-414), 90)

# Test 1013
# --- translated method: test1013 ---
objectArray0 = JArray(JClass("java.lang.Object"))(3)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
string0 = StringUtils.join(objectArray0, "p>/*<y7BEky1u", 2948, 2948)
boolean0 = StringUtils.containsNone(JObject(" 4e .eQ", JClass("CharSequence")), "")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "", 0, 2948)

# Test 867
# --- translated method: test867 ---
string0 = StringUtils.lowerCase("")
object0 = Object()
object1 = Object()
int0 = 2948
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("$u/c, JClass("java.lang.Object")))]lh0n"
objectArray0[2] = object0
objectArray0[3] = object0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "", 764, 9974)

# Test 1081
# --- translated method: test1081 ---
treeSet0 = TreeSet()
boolean0 = treeSet0.isEmpty()
linkedHashSet0 = LinkedHashSet(treeSet0)
char0 = ''
objectArray0 = JArray(JClass("java.lang.Object"))(0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '', (-414), 90)

# Test 1013
# --- translated method: test1013 ---
objectArray0 = JArray(JClass("java.lang.Object"))(3)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
string0 = StringUtils.join(objectArray0, "p>/*<y7BEky1u", 2948, 2948)
boolean0 = StringUtils.containsNone(JObject(" 4e .eQ", JClass("CharSequence")), "")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "", 0, 2948)

# Test 867
# --- translated method: test867 ---
string0 = StringUtils.lowerCase("")
object0 = Object()
object1 = Object()
int0 = 2948
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("$u/c, JClass("java.lang.Object")))]lh0n"
objectArray0[2] = object0
objectArray0[3] = object0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "", 764, 9974)

# Test 3378
# --- translated method: test3378 ---
string0 = "\\s+"
stringArray0 = StringUtils.split("The Array must not be None", "~GW]DF0]y^C-%I", 10)
string1 = StringUtils.join((Object[]) stringArray0)
char0 = '.'
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, '.', (-862), 1932)

# Test 3292
# --- translated method: test3292 ---
string0 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-763))
boolean0 = StringUtils.equals(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
string1 = StringUtils.overlay(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), 2, (-1054))
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
objectArray0[4] = JObject(None, JClass("java.lang.Object"))
string2 = StringUtils.join(objectArray0)
char0 = '0'
object0 = Object()
object1 = Object()
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "sk5Y", (-1054), 27)

# Test 2956
# --- translated method: test2956 ---
string0 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-763))
boolean0 = StringUtils.equals(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
string1 = StringUtils.overlay(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), 2, (-1054))
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
objectArray0[4] = JObject(None, JClass("java.lang.Object"))
string2 = StringUtils.join(objectArray0)
object0 = Object()
object1 = Object()
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "sk5Y", (-1054), 27)

# Test 2074
# --- translated method: test2074 ---
string0 = ""
stringArray0 = StringUtils.split("", "", 0)
string1 = StringUtils.join((Object[]) stringArray0)
string2 = " vs "
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "", 14, 234)

# Test 2705
# --- translated method: test2705 ---
stringArray0 = StringUtils.split("", "", 0)
string0 = StringUtils.join((Object[]) stringArray0)
string1 = " vs "
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, 'G', 0, 234)

# Test 3278
# --- translated method: test3278 ---
string0 = None
string1 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-763))
boolean0 = StringUtils.equals(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
string2 = StringUtils.overlay(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), 2, (-1054))
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
objectArray0[4] = JObject(None, JClass("java.lang.Object"))
string3 = StringUtils.join(objectArray0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '0', 2, 2241)

# Test 2298
# --- translated method: test2298 ---
string0 = None
string1 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-763))
boolean0 = StringUtils.equals(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
string2 = None
string3 = StringUtils.overlay(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), 2, (-1054))
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
objectArray0[4] = JObject(None, JClass("java.lang.Object"))
string4 = StringUtils.join(objectArray0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '0', 2, 2241)

# Test 1613
# --- translated method: test1613 ---
string0 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-763))
boolean0 = StringUtils.equals(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
int0 = StringUtils.indexOfAny(JObject(None, JClass("CharSequence")), "")
int1 = StringUtils.indexOfIgnoreCase(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")), (-1))
boolean1 = StringUtils.containsIgnoreCase(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
string1 = StringUtils.uncapitalize(JObject(None, JClass("java.lang.String")))
int2 = StringUtils.lastIndexOf(JObject("", JClass("CharSequence")), JObject(None, JClass("CharSequence")))
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
object0 = Object()
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, JObject(None, JClass("java.lang.String")), 16, 24)

# Test 1369
# --- translated method: test1369 ---
object0 = Object()
object1 = Object()
object2 = Object()
object3 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("NFD", JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, "NFD")
charSequenceArray0 = JArray(JClass("CharSequence"))(5)
charSequenceArray0[0] = JObject("NFD", JClass("CharSequence"))
charSequenceArray0[1] = JObject("NFD", JClass("CharSequence"))
int0 = StringUtils.indexOf(charSequenceArray0[1], 16, 2671)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) charSequenceArray0, "NFD", (-3012), 9985)

# Test 1304
# --- translated method: test1304 ---
string0 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-763))
boolean0 = StringUtils.equals(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
int0 = StringUtils.indexOfAny(JObject(None, JClass("CharSequence")), "")
boolean1 = StringUtils.containsIgnoreCase(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")))
string1 = StringUtils.uncapitalize(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.lastIndexOf(JObject("", JClass("CharSequence")), JObject(None, JClass("CharSequence")))
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
object0 = Object()
objectArray0[5] = object0
string2 = StringUtils.join(objectArray0, JObject(None, JClass("java.lang.String")))
charSequenceArray0 = JArray(JClass("CharSequence"))(3)
string3 = StringUtils.strip("")
charSequenceArray0[0] = JObject("", JClass("CharSequence"))
charSequenceArray0[1] = JObject(None, JClass("CharSequence"))
charSequenceArray0[2] = JObject(None, JClass("CharSequence"))
int2 = StringUtils.indexOfAny(JObject("java.lang.Object@38846306", JClass("CharSequence")), charSequenceArray0)
charArray0 = new char[1]
charArray0[0] = 'S'
boolean2 = StringUtils.containsOnly(JObject(None, JClass("CharSequence")), charArray0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '&', 0, 4096)

# Test 509
# --- translated method: test509 ---
string0 = ""
stringArray0 = StringUtils.split("", "", 0)
string1 = StringUtils.join((Object[]) stringArray0)
string2 = " vs "
char0 = 'G'
char1 = '%'
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, '%', (-1623), 234)

# Test 38
# --- translated method: test38 ---
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
object4 = Object()
objectArray0[4] = object4
object5 = Object()
objectArray0[5] = object5
string0 = "K][/pWsMn\\oFgSxco"
int0 = (-603)
int1 = 0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "K][/pWsMnoFgSxco", (-603), 0)

# Test 60
# --- translated method: test60 ---
string0 = StringUtils.reverse("J.I,)@YXU-")
boolean0 = StringUtils.isNumericSpace("-UXY@),I.J")
string1 = StringUtils.strip("", "defects4j.instrumentation.enabled")
boolean1 = StringUtils.isWhitespace("J.I,)@YXU-")
boolean2 = StringUtils.isBlank("")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = "J.I,)@YXU-"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = "J.I,)@YXU-"
stringArray0[6] = "defects4j.instrumentation.enabled"
stringArray0[7] = ""
stringArray0[8] = ""
string2 = StringUtils.replaceEach("J.I,)@YXU-", stringArray0, stringArray0)
string3 = StringUtils.rightPad("", 0)
string4 = StringUtils.substringAfterLast("", "")
string5 = StringUtils.trimToEmpty("")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 9
StringUtils.join((Object[]) stringArray0, "J.I,)@YXU-", 0, 65)

# Test 32
# --- translated method: test32 ---
string0 = "org.apache.commons.lang3.CharUtils"
string1 = StringUtils.stripToNull("org.apache.commons.lang3.CharUtils")
boolean0 = StringUtils.isAlphanumericSpace("org.apache.commons.lang3.CharUtils")
objectArray0 = JArray(JClass("java.lang.Object"))(9)
objectArray0[0] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[1] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
object0 = Object()
objectArray0[2] = object0
objectArray0[3] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[4] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[5] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[6] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[7] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[8] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
int0 = 481
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -898
StringUtils.join(objectArray0, '0', (-898), 481)

# Test 422
# --- translated method: test422 ---
string0 = "org.apache.commons.lang3.CharUtils"
string1 = StringUtils.stripToNull("org.apache.commons.lang3.CharUtils")
objectArray0 = JArray(JClass("java.lang.Object"))(9)
objectArray0[0] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
object0 = Object()
objectArray0[2] = object0
objectArray0[3] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[4] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[5] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[6] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
objectArray0[8] = JObject("org.apache.commons.lang3.CharUtils", JClass("java.lang.Object"))
int0 = 481
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -898
StringUtils.join(objectArray0, '0', (-898), 481)

# Test 76
# --- translated method: test76 ---
string0 = "vL9&70,QKRn0~A"
string1 = StringUtils.difference("vL9&70,QKRn0~A", "vL9&70,QKRn0~A")
boolean0 = StringUtils.equalsIgnoreCase("vL9&70,QKRn0~A", "")
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "")
int0 = 107
int1 = StringUtils.indexOf(JObject("vL9&70, JClass("CharSequence")),QKRn0~A", 107, (-1065))
string2 = "H2MoUP?SO"
string3 = StringUtils.substring("H2MoUP?SO", (-1))
int2 = StringUtils.indexOf(JObject("vL9&70, JClass("CharSequence")),QKRn0~A", (-1), (-1))
boolean1 = StringUtils.isNotBlank("")
boolean2 = StringUtils.containsWhitespace("vL9&70,QKRn0~A")
int3 = 798
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "H2MoUP?SO", 90, 798)

# Test 705
# --- translated method: test705 ---
string0 = ""
object0 = Object()
object1 = Object()
object2 = Object()
object3 = Object()
object4 = Object()
object5 = Object()
object6 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = object6
int0 = 3213
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "", 2518, 3213)

# Test 677
# --- translated method: test677 ---
string0 = StringUtils.defaultString("q^t_", "q^t_")
string1 = StringUtils.chop("q^t_")
boolean0 = StringUtils.endsWithIgnoreCase("q^t", "")
charArray0 = new char[6]
charArray0[0] = 'q'
charArray0[1] = ':'
charArray0[2] = '@'
charArray0[3] = ':'
charArray0[4] = 'q'
charArray0[5] = '1'
boolean1 = StringUtils.containsOnly(JObject("", JClass("CharSequence")), charArray0)
objectArray0 = JArray(JClass("java.lang.Object"))(8)
objectArray0[0] = JObject("q^t", JClass("java.lang.Object"))
objectArray0[1] = JObject(':', JClass("java.lang.Object"))
objectArray0[2] = JObject('1', JClass("java.lang.Object"))
objectArray0[3] = JObject("q^t", JClass("java.lang.Object"))
object0 = Object()
objectArray0[4] = object0
objectArray0[5] = JObject("q^t_", JClass("java.lang.Object"))
objectArray0[6] = JObject("q^t_", JClass("java.lang.Object"))
objectArray0[7] = JObject('q', JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 30
StringUtils.join(objectArray0, '@', 30, Integer.MAX_VALUE)

# Test 542
# --- translated method: test542 ---
int0 = StringUtils.indexOfAny(JObject(None, JClass("CharSequence")), "")
string0 = StringUtils.removeEnd("Q/-ClZd", JObject(None, JClass("java.lang.String")))
int1 = StringUtils.lastIndexOf(JObject("Q/-ClZd", JClass("CharSequence")), 0, 1131)
stringArray0 = StringUtils.splitByWholeSeparator("Q/-ClZd", JObject(None, JClass("java.lang.String")))
int2 = StringUtils.indexOfIgnoreCase(JObject("Q/-ClZd", JClass("CharSequence")), JObject(None, JClass("CharSequence")), (-1))
stringArray1 = StringUtils.stripAll(stringArray0, "")
string1 = StringUtils.uncapitalize(JObject(None, JClass("java.lang.String")))
string2 = StringUtils.substringAfterLast(JObject(None, JClass("java.lang.String")), "Q/-ClZd")
int3 = StringUtils.lastIndexOf(JObject("", JClass("CharSequence")), JObject("", JClass("CharSequence")), 16)
int4 = 122
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray1, "Q/-ClZd", (-1), 122)

# Test 529
# --- translated method: test529 ---
string0 = StringUtils.difference("vL9&70,QKRn0~A", "vL9&70,QKRn0~A")
boolean0 = StringUtils.equalsIgnoreCase("vL9&70,QKRn0~A", "")
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "")
int0 = StringUtils.indexOf(JObject("vL9&70, JClass("CharSequence")),QKRn0~A", 107, (-1065))
string1 = StringUtils.substring("H2MoUP?SO", (-1))
int1 = StringUtils.indexOf(JObject("vL9&70, JClass("CharSequence")),QKRn0~A", (-1), (-1))
boolean1 = StringUtils.isNotBlank("")
boolean2 = StringUtils.containsWhitespace("vL9&70,QKRn0~A")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "H2MoUP?SO", (-1065), 798)

# Test 185
# --- translated method: test185 ---
locale0 = Locale.UK
string0 = StringUtils.upperCase("", locale0)
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(8)
locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES
locale_FilteringModeArray0[0] = locale_FilteringMode0
locale_FilteringMode1 = Locale.FilteringMode.REJECT_EXTENDED_RANGES
locale_FilteringModeArray0[1] = locale_FilteringMode1
locale_FilteringMode2 = Locale.FilteringMode.REJECT_EXTENDED_RANGES
locale_FilteringModeArray0[2] = locale_FilteringMode2
string1 = StringUtils.center("", 92, '_')
stringArray0 = StringUtils.split("", JObject(None, JClass("java.lang.String")))
string2 = StringUtils.stripStart("c&< /VW", "____________________________________________________________________________________________")
int0 = StringUtils.indexOfAny(JObject("c&< /VW", JClass("CharSequence")), (CharSequence[]) stringArray0)
string3 = StringUtils.substring("", 1558)
locale1 = Locale.GERMANY
string4 = StringUtils.lowerCase(JObject(None, JClass("java.lang.String")), locale1)
int1 = StringUtils.indexOf(JObject("c&< /VW", JClass("CharSequence")), JObject("c&< /VW", JClass("CharSequence")))
string5 = StringUtils.join_original((Object[]) stringArray0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -651
StringUtils.join((Object[]) locale_FilteringModeArray0, 'X', (-651), (-445))

# Test 733
# --- translated method: test733 ---
string0 = StringUtils.chomp("")
int0 = StringUtils.indexOfIgnoreCase(JObject("", JClass("CharSequence")), JObject("", JClass("CharSequence")), 0)
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
object0 = Object()
objectArray0[1] = object0
string1 = StringUtils.join(objectArray0, "Array and element cannot both be None")
treeSet0 = TreeSet()
priorityQueue0 = PriorityQueue((SortedSet<? extends CharBuffer>) treeSet0)
string2 = StringUtils.join((Iterable<?>) priorityQueue0, ", Length: ")
string3 = None
string4 = StringUtils.swapCase(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.indexOf(JObject("Array and element cannot both be None", JClass("CharSequence")), 5)
objectArray1 = JArray(JClass("java.lang.Object"))(7)
objectArray1[0] = JObject(priorityQueue0, JClass("java.lang.Object"))
objectArray1[1] = JObject(", JClass("java.lang.Object")), Length: "
objectArray1[2] = JObject("java.text.Normalizer$Form", JClass("java.lang.Object"))
objectArray1[3] = JObject(", JClass("java.lang.Object")), Length: "
objectArray1[4] = JObject("Array and element cannot both be None", JClass("java.lang.Object"))
objectArray1[5] = JObject(priorityQueue0, JClass("java.lang.Object"))
objectArray1[6] = JObject(", JClass("java.lang.Object")), Length: "
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray1, "", 5, 8192)

# Test 616
# --- translated method: test616 ---
locale_FilteringMode0 = Locale.FilteringMode.EXTENDED_FILTERING
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(2)
locale_FilteringModeArray0[0] = locale_FilteringMode0
string0 = StringUtils.substring(JObject(None, JClass("java.lang.String")), Integer.MAX_VALUE)
locale0 = Locale.GERMANY
string1 = StringUtils.lowerCase("O8\"y+iUE3<.j", locale0)
int0 = StringUtils.indexOf(JObject("y1s=b<vl, JClass("CharSequence")),0POEMp", JObject(None, JClass("CharSequence")))
string2 = StringUtils.join_original((Object[]) locale_FilteringModeArray0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
StringUtils.join((Object[]) locale_FilteringModeArray0, 'g', (-1), 57)

# Test 18
# --- translated method: test18 ---
int0 = StringUtils.indexOfAny(JObject(None, JClass("CharSequence")), "")
string0 = "Q/-ClZd"
string1 = StringUtils.removeEnd("Q/-ClZd", JObject(None, JClass("java.lang.String")))
int1 = StringUtils.lastIndexOf(JObject("Q/-ClZd", JClass("CharSequence")), 0, 1131)
stringArray0 = StringUtils.splitByWholeSeparator("Q/-ClZd", JObject(None, JClass("java.lang.String")))
int2 = StringUtils.indexOfIgnoreCase(JObject("Q/-ClZd", JClass("CharSequence")), JObject(None, JClass("CharSequence")), (-1))
stringArray1 = StringUtils.stripAll(stringArray0, "")
string2 = StringUtils.uncapitalize(JObject(None, JClass("java.lang.String")))
string3 = StringUtils.substringAfterLast(JObject(None, JClass("java.lang.String")), "Q/-ClZd")
int3 = StringUtils.lastIndexOf(JObject("", JClass("CharSequence")), JObject("", JClass("CharSequence")), 16)
int4 = 122
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray1, "Q/-ClZd", (-1), 122)

# Test 58
# --- translated method: test58 ---
string0 = StringUtils.stripToEmpty("0^o8?(U:.SU7N.xr")
int0 = StringUtils.lastOrdinalIndexOf("0^o8?(U:.SU7N.xr", "0^o8?(U:.SU7N.xr", 646)
boolean0 = StringUtils.isEmpty("0^o8?(U:.SU7N.xr")
string1 = StringUtils.replaceOnce("0^o8?(U:.SU7N.xr", "0^o8?(U:.SU7N.xr", "0^o8?(U:.SU7N.xr")
string2 = StringUtils.leftPad("", 0)
string3 = StringUtils.reverse("Minimum abbreviation width with offset is 7")
charSequenceArray0 = JArray(JClass("CharSequence"))(8)
charSequenceArray0[0] = JObject("0^o8?(U:.SU7N.xr", JClass("CharSequence"))
charSequenceArray0[1] = JObject("", JClass("CharSequence"))
charSequenceArray0[2] = JObject("7 si tesffo htiw htdiw noitaiverbba muminiM", JClass("CharSequence"))
charSequenceArray0[3] = JObject("", JClass("CharSequence"))
string4 = StringUtils.removeEndIgnoreCase(JObject(None, JClass("java.lang.String")), "")
charSequenceArray0[4] = JObject(None, JClass("CharSequence"))
charSequenceArray0[5] = JObject("7 si tesffo htiw htdiw noitaiverbba muminiM", JClass("CharSequence"))
charSequenceArray0[6] = JObject("7 si tesffo htiw htdiw noitaiverbba muminiM", JClass("CharSequence"))
charSequenceArray0[7] = JObject("0^o8?(U:.SU7N.xr", JClass("CharSequence"))
boolean1 = StringUtils.endsWithAny("0^o8?(U:.SU7N.xr", charSequenceArray0)
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -520
StringUtils.join(objectArray0, '}', (-520), 65)

# Test 464
# --- translated method: test464 ---
string0 = "9&H\\JssL77f"
int0 = 1
string1 = StringUtils.right("9&HJssL77f", 1)
int1 = StringUtils.length("f")
string2 = StringUtils.uncapitalize("f")
boolean0 = StringUtils.isNotEmpty("f")
string3 = StringUtils.lowerCase("f")
int2 = StringUtils.getLevenshteinDistance(JObject("f", JClass("CharSequence")), JObject("9&HJssL77f", JClass("CharSequence")), 1678)
boolean1 = StringUtils.containsIgnoreCase("f", "f")
boolean2 = StringUtils.contains(JObject("f", JClass("CharSequence")), 1)
objectArray0 = JArray(JClass("java.lang.Object"))(2)
object0 = Object()
objectArray0[0] = object0
objectArray0[1] = JObject("9&HJssL77f", JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "f", 1, 1678)

# Test 1012
# --- translated method: test1012 ---
string0 = StringUtils.rightPad("+B9U('+14aNWMqN", 0, "+B9U('+14aNWMqN")
string1 = StringUtils.substring("+B9U('+14aNWMqN", 0)
boolean0 = StringUtils.isAlpha("+B9U('+14aNWMqN")
objectArray0 = JArray(JClass("java.lang.Object"))(2)
char0 = 'Q'
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -813
StringUtils.join(objectArray0, 't', (-813), 0)

# Test 50
# --- translated method: test50 ---
objectArray0 = JArray(JClass("java.lang.Object"))(5)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
object4 = Object()
objectArray0[4] = object4
int0 = (-1373)
string0 = StringUtils.join(objectArray0, 'Q', (-813), (-1373))
char0 = 'E'
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -813
StringUtils.join(objectArray0, 'E', (-813), 0)

# Test 803
# --- translated method: test803 ---
objectArray0 = JArray(JClass("java.lang.Object"))(5)
object0 = Object()
objectArray0[0] = object0
objectArray0[1] = object0
object1 = Object()
objectArray0[2] = object1
object2 = Object()
objectArray0[3] = object2
object3 = Object()
objectArray0[4] = object3
int0 = (-1373)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -813
StringUtils.join(objectArray0, 'Q', (-813), 0)

# Test 4
# --- translated method: test4 ---
string0 = ",E,w@YkOBG"
string1 = StringUtils.chop(",E,w@YkOBG")
charSequenceArray0 = JArray(JClass("CharSequence"))(3)
charSequenceArray0[0] = JObject(", JClass("CharSequence")),E,w@YkOBG"
charSequenceArray0[1] = JObject(", JClass("CharSequence")),E,w@YkOBG"
charSequenceArray0[2] = JObject(", JClass("CharSequence")),E,w@YkOBG"
boolean0 = StringUtils.endsWithAny(",E,w@YkOB", charSequenceArray0)
string2 = StringUtils.rightPad(",E,w@YkOBG", 0)
boolean1 = StringUtils.isNotEmpty(",E,w@YkOBG")
string3 = "CL#&0pE"
stringArray0 = None
stringArray1 = JArray(JClass("java.lang.String"))(0)
string4 = StringUtils.replaceEach("CL#&0pE", (String[]) None, stringArray1)
string5 = StringUtils.removeEndIgnoreCase("CL#&0pE", "CL#&0pE")
stringUtils0 = StringUtils()
charArray0 = new char[7]
charArray0[0] = 'J'
charArray0[1] = 'J'
charArray0[2] = 's'
charArray0[3] = '4'
charArray0[4] = '\"'
charArray0[5] = '\''
charArray0[6] = '0'
int0 = StringUtils.indexOfAny(JObject(", JClass("CharSequence")),E,w@YkOBG", charArray0)
string6 = StringUtils.upperCase("^")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) charSequenceArray0, "", 0, 64)

# Test 955
# --- translated method: test955 ---
string0 = StringUtils.upperCase(JObject(None, JClass("java.lang.String")))
string1 = StringUtils.replaceOnce(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
boolean0 = StringUtils.containsOnly(JObject(None, JClass("CharSequence")), (char[]) None)
string2 = ""
boolean1 = StringUtils.containsNone(JObject(None, JClass("CharSequence")), "defects4j.instrumentation.enabled")
string3 = StringUtils.strip("lC,5\"8]:d%W.F", "defects4j.instrumentation.enabled")
string4 = "\\u0"
string5 = StringUtils.trim(string4)
object0 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(3)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject(string5, JClass("java.lang.Object"))
objectArray0[2] = JObject("lC, JClass("java.lang.Object")),5\"8]:d%W.F"
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 128
StringUtils.join(objectArray0, '/', 128, 9975)

# Test 918
# --- translated method: test918 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0, '*', 0, 0)
charArray0 = new char[7]
charArray0[0] = '*'
charArray0[1] = '*'
charArray0[2] = '*'
charArray0[3] = '*'
charArray0[5] = '*'
charArray0[6] = '*'
boolean0 = StringUtils.containsNone(JObject("", JClass("CharSequence")), charArray0)
stringArray0 = StringUtils.splitPreserveAllTokens("")
string1 = StringUtils.right("", 0)
string2 = StringUtils.strip("7>k8E?6<)i7(m")
string3 = StringUtils.reverseDelimited(", Length: ", '*')
string4 = "o$AtOVfzAP8B-"
string5 = StringUtils.repeat(JObject(None, JClass("java.lang.String")), "o$AtOVfzAP8B-", (-3308))
int0 = StringUtils.length(", Length: ")
string6 = " is not in the range '0' - '9'"
stringArray1 = StringUtils.splitByWholeSeparatorPreserveAllTokens(";n=]dtEm/1cZG&", "", 55)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray1, 'm', 2458, 2610)

# Test 2525
# --- translated method: test2525 ---
objectArray0 = JArray(JClass("java.lang.Object"))(4)
object0 = Object()
objectArray0[1] = object0
object1 = Object()
objectArray0[2] = object1
locale_Category0 = Locale.Category.DISPLAY
locale_CategoryArray0 = JArray(JClass("Category"))(3)
locale_CategoryArray0[1] = locale_Category0
locale_Category1 = Locale.Category.FORMAT
locale_CategoryArray0[2] = locale_Category1
string0 = StringUtils.join(locale_CategoryArray0)
boolean0 = StringUtils.isAlphanumericSpace("DISPLAYFORMAT")
string1 = StringUtils.chop("MPZL4.Qk:i?+J")
int0 = StringUtils.lastIndexOf(JObject(None, JClass("CharSequence")), JObject("DISPLAYFORMAT", JClass("CharSequence")))
boolean1 = StringUtils.containsWhitespace("MPZL4.Qk:i?+")
stringArray0 = StringUtils.split("MPZL4.Qk:i?+", 'U')
boolean2 = StringUtils.isNotBlank("DISPLAYFORMAT")
boolean3 = StringUtils.containsOnly(JObject("MPZL4.Qk:i?+J", JClass("CharSequence")), "$")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, 'U', (-2698), 673)

# Test 2174
# --- translated method: test2174 ---
treeSet0 = TreeSet()
iterator0 = treeSet0.descendingIterator()
string0 = StringUtils.join(iterator0, "r4fRks$g 5")
object0 = Object()
locale_Category0 = Locale.Category.DISPLAY
locale_CategoryArray0 = JArray(JClass("Category"))(3)
locale_CategoryArray0[1] = locale_Category0
string1 = StringUtils.join(locale_CategoryArray0)
boolean0 = StringUtils.containsNone(JObject("", JClass("CharSequence")), "O}D[Fn|U0")
class0 = JClass("java.lang.Object")
serviceLoader0 = ServiceLoader.load(class0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) locale_CategoryArray0, 'Q', (-2598), 1078)

# Test 2999
# --- translated method: test2999 ---
treeSet0 = TreeSet()
iterator0 = treeSet0.descendingIterator()
string0 = StringUtils.join(iterator0, "r4fRks$g 5")
object0 = Object()
locale_Category0 = Locale.Category.DISPLAY
locale_CategoryArray0 = JArray(JClass("Category"))(3)
locale_CategoryArray0[1] = locale_Category0
string1 = StringUtils.join(locale_CategoryArray0)
boolean0 = StringUtils.containsNone(JObject("", JClass("CharSequence")), "O}D[Fn|U0")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) locale_CategoryArray0, 'Q', (-2598), 1078)

# Test 2991
# --- translated method: test2991 ---
charBuffer0 = CharBuffer.allocate(656)
locale_CategoryArray0 = JArray(JClass("Category"))(0)
string0 = StringUtils.join(locale_CategoryArray0)
boolean0 = StringUtils.isAlphanumericSpace("")
string1 = "\\u0"
string2 = StringUtils.chop("BMm(%`aC^owg")
string3 = StringUtils.defaultString("BMm(%`aC^owg")
int0 = StringUtils.lastIndexOf(JObject("BMm(%`aC^owg", (CharSequence) string1), JClass("CharSequence"))
boolean1 = StringUtils.isNotBlank("nIJ-U[Xra1")
string4 = StringUtils.remove("LC}nF2dDWZ,", 'W')
string5 = StringUtils.uncapitalize("7~)LWEP<")
int1 = StringUtils.lastIndexOfIgnoreCase(JObject("7~, JClass("CharSequence")))LWEP<", JObject("BMm(%`aC^owg", 2917), JClass("CharSequence"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) locale_CategoryArray0, "", (-432), 32)

# Test 2931
# --- translated method: test2931 ---
objectArray0 = JArray(JClass("java.lang.Object"))(20)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[6] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
string0 = StringUtils.join(objectArray0, 'h')
stringArray0 = StringUtils.split("java.lang.Object@1a4cbb95hhjava.lang.Object@7072a153hjava.lang.Object@6794a5dehhhjava.lang.Object@6519d49fhhhhhhhhhhhhh", 'h')
boolean0 = StringUtils.isNotBlank("java.lang.Object@1a4cbb95hhjava.lang.Object@7072a153hjava.lang.Object@6794a5dehhhjava.lang.Object@6519d49fhhhhhhhhhhhhh")
boolean1 = StringUtils.containsOnly(JObject("java.lang.Object@1a4cbb95hhjava.lang.Object@7072a153hjava.lang.Object@6794a5dehhhjava.lang.Object@6519d49fhhhhhhhhhhhhh", JClass("CharSequence")), "java.text.Normalizer$Form")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '&', (-1138), 1498)

# Test 2503
# --- translated method: test2503 ---
objectArray0 = JArray(JClass("java.lang.Object"))(4)
object0 = Object()
objectArray0[1] = object0
object1 = Object()
objectArray0[2] = object1
object2 = Object()
string0 = StringUtils.stripStart("x-uHXl(", "org.apache.commons.lang3.CharSequenceUtilsorg.apache.commons.lang3.CharSequenceUtils")
stringArray0 = StringUtils.split("org.apache.commons.lang3.CharSequenceUtilsorg.apache.commons.lang3.CharSequenceUtils", 'P')
string1 = StringUtils.join_original(objectArray0)
boolean0 = StringUtils.isNotBlank("org.apache.commons.lang3.CharSequenceUtilsorg.apache.commons.lang3.CharSequenceUtils")
string2 = StringUtils.remove("org.apache.commons.lang3.CharSequenceUtilsorg.apache.commons.lang3.CharSequenceUtils", '`')
int0 = StringUtils.lastIndexOfIgnoreCase(JObject("java.lang.Object@62aebbf8java.lang.Object@4d59ead1", JClass("CharSequence")), JObject("x-uHXl(", 32), JClass("CharSequence"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "_03p", (-3203), 32)

# Test 3013
# --- translated method: test3013 ---
string0 = StringUtils.join((Locale.Category[]) None)
object0 = Object()
object1 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("BMm(%`aC^owg", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, 'Q')
string2 = "+oF\"B78<L8ySnF"
int0 = (-905)
string3 = StringUtils.rightPad("+oF\"B78<L8ySnF", (-905), "vp8;k2vfq)WmA")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "BMm(%`aC^owg", (-2004), (-331))

# Test 3295
# --- translated method: test3295 ---
treeSet0 = TreeSet()
iterator0 = treeSet0.descendingIterator()
locale_CategoryArray0 = JArray(JClass("Category"))(2)
locale_Category0 = Locale.Category.FORMAT
locale_CategoryArray0[0] = locale_Category0
locale_Category1 = Locale.Category.DISPLAY
locale_CategoryArray0[1] = locale_Category1
string0 = StringUtils.join(locale_CategoryArray0)
boolean0 = StringUtils.isAlphanumericSpace("FORMATDISPLAY")
string1 = StringUtils.chop("FORMATDISPLAY")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) locale_CategoryArray0, 'J', 127, 2752)

# Test 1459
# --- translated method: test1459 ---
string0 = StringUtils.upperCase(")qOnc,N<L]Z[")
charArray0 = new char[1]
charArray0[0] = '['
boolean0 = StringUtils.containsAny(JObject(", JClass("CharSequence")))QONC,N<L]Z[", charArray0)
int0 = StringUtils.indexOfAnyBut(JObject(", JClass("CharSequence")))QONC,N<L]Z[", charArray0)
boolean1 = StringUtils.isNotEmpty(")qOnc,N<L]Z[")
objectArray0 = JArray(JClass("java.lang.Object"))(8)
objectArray0[0] = JObject(", JClass("java.lang.Object")))QONC,N<L]Z["
objectArray0[1] = JObject('[', JClass("java.lang.Object"))
objectArray0[2] = JObject(", JClass("java.lang.Object")))QONC,N<L]Z["
object0 = Object()
objectArray0[3] = object0
objectArray0[4] = JObject(", JClass("java.lang.Object")))QONC,N<L]Z["
objectArray0[5] = JObject('[', JClass("java.lang.Object"))
object1 = Object()
string1 = StringUtils.join(objectArray0, '@')
string2 = StringUtils.replaceChars(")QONC,N<L]Z[", "c-h9", "]")
string3 = StringUtils.reverse("Arguments cannot both be nullB")
boolean2 = StringUtils.isEmpty("Bllun eb htob tonnac stnemugrA")
string4 = StringUtils.lowerCase("]")
charBuffer0 = CharBuffer.wrap(JObject("Bllun eb htob tonnac stnemugrA", JClass("CharSequence")))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, 'T', 0, 583)

# Test 1302
# --- translated method: test1302 ---
string0 = StringUtils.defaultString("M?5lsLb73l|v|*", "Search and Replace array lengths don't match: ")
string1 = StringUtils.chomp(" ")
string2 = StringUtils.upperCase(" ")
int0 = StringUtils.lastIndexOf(JObject(" ", JClass("CharSequence")), JObject("M?5lsLb73l|v|*", JClass("CharSequence")))
boolean0 = StringUtils.containsWhitespace("Search and Replace array lengths don't match: ")
stringArray0 = StringUtils.split("[hDIclone", 'e')
string3 = StringUtils.join_original((Object[]) stringArray0)
boolean1 = StringUtils.isNotBlank("Search and Replace array lengths don't match: ")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "M?5lsLb73l|v|*", (-1), 5)

# Test 265
# --- translated method: test265 ---
string0 = "8t~iUF*"
string1 = StringUtils.strip("8t~iUF*")
int0 = StringUtils.indexOfAny(JObject("8t~iUF*", JClass("CharSequence")), "8t~iUF*")
boolean0 = StringUtils.containsOnly(JObject("8t~iUF*", JClass("CharSequence")), JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "8t~iUF*"
stringArray1 = StringUtils.stripAll(stringArray0, "8t~iUF*")
string2 = "f"
string3 = StringUtils.stripStart(JObject(None, JClass("java.lang.String")), "f")
boolean1 = StringUtils.isNotEmpty("8t~iUF*")
int1 = StringUtils.lastOrdinalIndexOf(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")), 0)
string4 = StringUtils.removeEnd("x-uHXl(", "8t~iUF*")
string5 = StringUtils.chop("x-uHXl(")
int2 = StringUtils.lastIndexOf(JObject(None, JClass("CharSequence")), JObject("8t~iUF*", JClass("CharSequence")))
object0 = Object()
object1 = Object()
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "", (-1117), 33)

# Test 1760
# --- translated method: test1760 ---
string0 = StringUtils.difference(";]1UF50l[", ";]1UF50l[")
string1 = StringUtils.reverseDelimited("", '?')
string2 = StringUtils.swapCase(", '")
string3 = StringUtils.uncapitalize("")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = ";]1UF50l["
stringArray0[1] = "..."
stringArray0[2] = ", '"
string4 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0)
int0 = StringUtils.indexOfAny(JObject("z'$77b", JClass("CharSequence")), "")
string5 = StringUtils.lowerCase("")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 5
StringUtils.join((Object[]) stringArray0, "", 5, 1736)

# Test 1589
# --- translated method: test1589 ---
string0 = "[z![m\"k:1>16"
string1 = ""
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("[z![m\"k:1>16", "")
string2 = StringUtils.upperCase("")
string3 = StringUtils.getCommonPrefix(stringArray0)
string4 = "..."
string5 = StringUtils.stripEnd("", "...")
string6 = "^R /\"we!Pa*b"
string7 = StringUtils.deleteWhitespace("")
int0 = (-976)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -976
StringUtils.join((Object[]) stringArray0, ',', (-976), (-486))

# Test 944
# --- translated method: test944 ---
string0 = "MEHQe"
string1 = StringUtils.substring("MEHQe", (-1360), 116)
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "MEHQe"
string2 = StringUtils.getCommonPrefix(stringArray0)
string3 = StringUtils.stripEnd("MEHQe", "org.apache.commons.lang3.CharUtils")
string4 = StringUtils.lowerCase(JObject(None, JClass("java.lang.String")))
int0 = 5
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -7
StringUtils.join((Object[]) stringArray0, ',', (-7), 5)

# Test 1747
# --- translated method: test1747 ---
string0 = StringUtils.difference(";]1UF50l[", ";]1UF50l[")
string1 = StringUtils.reverseDelimited("", '?')
string2 = StringUtils.substringAfter("", ", '")
string3 = StringUtils.uncapitalize("")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[1] = "..."
stringArray0[2] = ", '"
string4 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0)
int0 = StringUtils.indexOfAny(JObject("z'$77b", JClass("CharSequence")), "")
string5 = StringUtils.center("K~hKDIJb[(\u0002", JInt('?'))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
StringUtils.join((Object[]) stringArray0, "", (-1), 1736)

# Test 62
# --- translated method: test62 ---
string0 = StringUtils.substringAfterLast(", Length: 0", " is not in the range '0' - '9'")
int0 = StringUtils.ordinalIndexOf("", ", Length: 0", 4324)
string1 = StringUtils.rightPad(", Length: 0", 4324)
boolean0 = StringUtils.isAllLowerCase(" is not in the range '0' - '9'")
string2 = StringUtils.chop("zfF")
string3 = ""
string4 = StringUtils.chomp("")
stringArray0 = StringUtils.split("zf", "", 0)
string5 = StringUtils.join((Object[]) stringArray0)
string6 = StringUtils.upperCase(string1)
boolean1 = StringUtils.containsWhitespace(string6)
string7 = StringUtils.substring("", (-1))
string8 = StringUtils.mid(string6, 33, 33)
string9 = StringUtils.replaceOnce("                                 ", "zfF", "Mh#^1M1T8%vu+>Q")
string10 = StringUtils.stripEnd(string6, "fO^")
string11 = StringUtils.replaceOnce("", string6, "5N:hj=,5j&O:{dW]^%")
int1 = StringUtils.lastIndexOf(JObject("", JClass("CharSequence")), JObject("", JClass("CharSequence")), 33)
linkedList0 = LinkedList()
# Undeclared exception: java.util.NoSuchElementException
# no message in exception (getMessage() returned null)
linkedList0.removeLast()
} catch(Throwable t) {
verifyOracleException(t)

# Test 60
# --- translated method: test60 ---
string0 = "9n\"gBF+;pWtA-<"
stringArray0 = StringUtils.splitPreserveAllTokens("9n\"gBF+;pWtA-<", "9n\"gBF+;pWtA-<", 2935)
stringUtils0 = StringUtils()
string1 = StringUtils.uncapitalize("9n\"gBF+;pWtA-<")
stringArray1 = JArray(JClass("java.lang.String"))(0)
string2 = StringUtils.replaceEachRepeatedly("9n\"gBF+;pWtA-<", stringArray0, stringArray1)
int0 = StringUtils.indexOfAny(JObject("", JClass("CharSequence")), "9n\"gBF+;pWtA-<")
string3 = StringUtils.center("K~hKDIJb[(\u0002", (-1))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
StringUtils.join((Object[]) stringArray0, "vb:9ib'VK", (-1), 2935)

# Test 14
# --- translated method: test14 ---
string0 = ""
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "")
stringArray1 = StringUtils.split("", "", 50)
string1 = StringUtils.substringAfterLast("}kFhM^%Ot", "")
string2 = StringUtils.replaceOnce("", "", "")
string3 = StringUtils.defaultString("")
string4 = StringUtils.remove("", "NFD")
string5 = "The character "
stringArray2 = StringUtils.splitPreserveAllTokens("The character ", JObject(None, JClass("java.lang.String")), 50)
string6 = StringUtils.lowerCase("X'&ZTv%q0r7G|g")
int0 = 0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 0
StringUtils.join((Object[]) stringArray1, '|', 0, 50)

# Test 60
# --- translated method: test60_dup1 ---
string0 = "9n\"gBF+;pWtA-<"
stringArray0 = StringUtils.splitPreserveAllTokens("9n\"gBF+;pWtA-<", "9n\"gBF+;pWtA-<", 2935)
stringUtils0 = StringUtils()
string1 = StringUtils.uncapitalize("9n\"gBF+;pWtA-<")
stringArray1 = JArray(JClass("java.lang.String"))(0)
string2 = StringUtils.replaceEachRepeatedly("9n\"gBF+;pWtA-<", stringArray0, stringArray1)
int0 = StringUtils.indexOfAny(JObject("", JClass("CharSequence")), "9n\"gBF+;pWtA-<")
string3 = StringUtils.center("K~hKDIJb[(\u0002", (-1))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
StringUtils.join((Object[]) stringArray0, "vb:9ib'VK", (-1), 2935)

# Test 14
# --- translated method: test14_dup1 ---
string0 = ""
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "")
stringArray1 = StringUtils.split("", "", 50)
string1 = StringUtils.substringAfterLast("}kFhM^%Ot", "")
string2 = StringUtils.replaceOnce("", "", "")
string3 = StringUtils.defaultString("")
string4 = StringUtils.remove("", "NFD")
string5 = "The character "
stringArray2 = StringUtils.splitPreserveAllTokens("The character ", JObject(None, JClass("java.lang.String")), 50)
string6 = StringUtils.lowerCase("X'&ZTv%q0r7G|g")
int0 = 0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 0
StringUtils.join((Object[]) stringArray1, '|', 0, 50)

# Test 2802
# --- translated method: test2802 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0)
string1 = StringUtils.remove(JObject(None, JClass("java.lang.String")), "")
charBuffer0 = CharBuffer.allocate(126)
charBuffer1 = charBuffer0.duplicate()
string2 = "Strings must not be None"
string3 = StringUtils.chomp("Strings must not be None", "")
locale0 = Locale.ITALY
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '|', 65, 123)

# Test 2793
# --- translated method: test2793 ---
charArray0 = new char[3]
charArray0[0] = 'o'
charArray0[1] = 'M'
charArray0[2] = 'H'
charBuffer0 = CharBuffer.wrap(charArray0)
boolean0 = StringUtils.isNumeric(charBuffer0)
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(5)
charBuffer1 = CharBuffer.allocate(2)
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
charBuffer2 = CharBuffer.wrap(charArray1)
charBufferArray0[3] = charBuffer2
charBuffer3 = charBuffer2.get(charArray0)
charBufferArray0[4] = charBuffer0
string0 = StringUtils.join(charBufferArray0)
string1 = StringUtils.removeEndIgnoreCase("oMooMooMoMHHoMo", "oMooMooMoMHHoMo")
charBuffer4 = charBuffer2.duplicate()
charBuffer5 = charBuffer2.put('o')
string2 = StringUtils.chomp("", "")
locale0 = Locale.ITALY
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) charBufferArray0, '|', 1631, 8192)

# Test 1966
# --- translated method: test1966 ---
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
string1 = StringUtils.removeEndIgnoreCase("oMooMooMoMHHoMo", "oMooMooMoMHHoMo")
charBuffer3 = charBuffer1.duplicate()
charBuffer4 = charBuffer1.put('o')
string2 = StringUtils.chomp("", "")
locale0 = Locale.ITALY
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) charBufferArray0, '|', 1631, 8192)

# Test 2571
# --- translated method: test2571 ---
charBuffer0 = CharBuffer.allocate(1446)
string0 = "E>*~xJ&c"
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(charBuffer0, JClass("java.lang.Object"))
objectArray0[3] = JObject("E>*~xJ&c", JClass("java.lang.Object"))
charBuffer1 = charBuffer0.put("ii+")
charArray0 = new char[3]
charArray0[0] = 'q'
charArray0[1] = 'W'
charArray0[2] = '['
charBuffer2 = charBuffer1.get(charArray0)
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(1)
charBufferArray0[0] = charBuffer1
string1 = StringUtils.join(charBufferArray0)
string2 = "\\u0"
string3 = StringUtils.removeEndIgnoreCase(string2, "r&Vl?E*Pki=")
charBuffer3 = charBuffer0.duplicate()
string4 = StringUtils.chomp(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
locale0 = Locale.ITALY
string5 = StringUtils.lowerCase(JObject(None, JClass("java.lang.String")), locale0)
boolean0 = StringUtils.isNotBlank(JObject(None, JClass("CharSequence")))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) charBufferArray0, "Y1)", (-2053), (-1303))

# Test 2761
# --- translated method: test2761 ---
string0 = StringUtils.swapCase("[Defects4J_BugReport_Violation]")
int0 = StringUtils.indexOf(JObject("[dEFECTS4j_bUGrEPORT_vIOLATION]", JClass("CharSequence")), 1040)
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[1] = JObject("[Defects4J_BugReport_Violation]", JClass("java.lang.Object"))
objectArray0[1] = JObject("[Defects4J_BugReport_Violation]", JClass("java.lang.Object"))
string1 = StringUtils.join(objectArray0, ';', 1296, 1040)
int1 = StringUtils.lastIndexOf(JObject("[Defects4J_BugReport_Violation]", JClass("CharSequence")), JObject("[dEFECTS4j_bUGrEPORT_vIOLATION]", JClass("CharSequence")))
stringArray0 = StringUtils.splitByWholeSeparator(", 'cuc", "ESkt_4^Oa", (-2568))
boolean0 = StringUtils.isAlphaSpace("ESkt_4^Oa")
stringArray1 = StringUtils.splitPreserveAllTokens("", ';')
stringArray2 = JArray(JClass("java.lang.String"))(1)
stringArray2[0] = ", '"
stringArray3 = StringUtils.stripAll(stringArray2, "[dEFECTS4j_bUGrEPORT_vIOLATION]")
string2 = StringUtils.join((Object[]) stringArray1)
string3 = StringUtils.chomp(", '", "[dEFECTS4j_bUGrEPORT_vIOLATION]")
locale0 = Locale.ITALY
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, ';', 1, 347)

# Test 2853
# --- translated method: test2853 ---
charBuffer0 = CharBuffer.allocate(1446)
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(charBuffer0, JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
charBuffer1 = charBuffer0.put("ii+")
string0 = StringUtils.join(objectArray0, "p#X#41R3)Z85", 90, (-4149))
charBuffer2 = charBuffer1.put("p#X#41R3)Z85")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "TimeToLive of ", 1, 242)

# Test 1888
# --- translated method: test1888 ---
charArray0 = new char[3]
charArray0[0] = 'o'
charArray0[1] = 'M'
charArray0[2] = 'H'
charBuffer0 = CharBuffer.wrap(charArray0)
boolean0 = StringUtils.isNumeric(charBuffer0)
charBuffer1 = CharBuffer.wrap(charArray0)
charBuffer2 = charBuffer1.get(charArray0)
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(4)
charBufferArray0[0] = charBuffer2
charBufferArray0[1] = charBuffer2
charBufferArray0[2] = charBuffer0
charBufferArray0[3] = charBuffer0
string0 = StringUtils.join(charBufferArray0)
string1 = "\\u0"
string2 = StringUtils.removeEndIgnoreCase(string1, "znBIr5>D<QgZ0")
charBuffer3 = charBuffer0.duplicate()
string3 = StringUtils.chomp("oMHoMH", string1)
locale0 = Locale.ITALY
string4 = StringUtils.lowerCase("}RZ1G:]N''", locale0)
boolean1 = StringUtils.isNotBlank(charBuffer0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) charBufferArray0, JObject(None, JClass("java.lang.String")), (-3306), (-2053))

# Test 1276
# --- translated method: test1276 ---
charBuffer0 = CharBuffer.allocate(1446)
string0 = "..."
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(charBuffer0, JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
charBuffer1 = charBuffer0.put("ii+")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "p#X#41R3)Z85", 90, 1446)

# Test 516
# --- translated method: test516 ---
charBuffer0 = CharBuffer.allocate(1446)
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(charBuffer0, JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
charBuffer1 = charBuffer0.put("ii+")
string0 = StringUtils.join(objectArray0, "p#X#41R3)Z85", 90, (-4149))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "rZ;lu\"n/r"
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = "IllegalAccessException occurred"
stringArray0[6] = "..."
stringArray0[7] = ""
string1 = StringUtils.replaceEachRepeatedly("org.apache.commons.lang3.ArrayUtils", stringArray0, stringArray0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, 'u', 2, 256)

# Test 2445
# --- translated method: test2445 ---
charBuffer0 = CharBuffer.allocate(1466)
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(charBuffer0, JClass("java.lang.Object"))
charBuffer1 = charBuffer0.put("ii+")
string0 = StringUtils.join(objectArray0, "p#X#41R3)Z85", 90, (-4149))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '\'', (-4149), 1466)

# Test 1017
# --- translated method: test1017 ---
string0 = StringUtils.stripAccents("C/U30VH")
stringArray0 = StringUtils.split("", "Wsx", 1011)
char0 = 'K'
stringArray1 = StringUtils.split("C/U30VH", 'K')
boolean0 = StringUtils.startsWith("C/U30VH", "")
stringArray2 = StringUtils.splitByWholeSeparator("sun.text.Normalizer", ";I';k/~yEJp", 1011)
string1 = "(nyZHGsc%\"Knzh"
string2 = StringUtils.replaceOnce("Wsx", "(nyZHGsc%\"Knzh", "")
boolean1 = StringUtils.equals(JObject("C/U30VH", JClass("CharSequence")), JObject("Wsx", JClass("CharSequence")))
string3 = ""
string4 = StringUtils.uncapitalize("")
string5 = StringUtils.substring("Wsx", 2271, 2271)
string6 = StringUtils.right("C/U30VH", 2271)
string7 = StringUtils.capitalize("")
boolean2 = StringUtils.endsWith("", "")
locale_CategoryArray0 = JArray(JClass("Category"))(1)
string8 = StringUtils.join(locale_CategoryArray0)
int0 = StringUtils.indexOf(JObject("", JClass("CharSequence")), JObject("Wsx", JClass("CharSequence")), 2271)
stringArray3 = StringUtils.split(JObject(None, JClass("java.lang.String")))
string9 = StringUtils.abbreviateMiddle("mR_2V|D#", "mR_2V|D#", 1011)
stringArray4 = StringUtils.splitPreserveAllTokens("sun.text.Normalizer")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) locale_CategoryArray0, "Search and Replace array lengths don't match: Search and Replace array lengths don't match: ", (-623), (-477))

# Test 935
# --- translated method: test935 ---
charSequenceArray0 = JArray(JClass("CharSequence"))(1)
string0 = StringUtils.chomp(" is not in the range '0' - '9'", "[jRqr*:h`DHl")
string1 = StringUtils.lowerCase(" is not in the range '0' - '9'")
boolean0 = StringUtils.equalsIgnoreCase(" is not in the range '0' - '9'", " is not in the range '0' - '9'")
boolean1 = StringUtils.isWhitespace(" is not in the range '0' - '9'")
int0 = StringUtils.indexOfIgnoreCase(JObject(" is not in the range '0' - '9'", JClass("CharSequence")), JObject(" is not in the range '0' - '9'", JClass("CharSequence")), 3)
boolean2 = StringUtils.isEmpty(" is not in the range '0' - '9'")
int1 = StringUtils.indexOfDifference(JObject(" is not in the range '0' - '9'", JClass("CharSequence")), JObject(" is not in the range '0' - '9'", JClass("CharSequence")))
string2 = StringUtils.left("PEr", (-2453))
string3 = StringUtils.reverseDelimited("The character must not be nullThe character must not be None", '\u001B')
string4 = StringUtils.substring("IllegalArgumentException occurred", (-1), 3)
boolean3 = StringUtils.isBlank("The character must not be nullThe character must not be None")
string5 = "/4R4J"
string6 = StringUtils.reverseDelimited("NSw7k1", 'j')
string7 = StringUtils.reverseDelimited("The character must not be nullThe character must not be None", 'J')
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
StringUtils.join((Object[]) charSequenceArray0, 'j', (-1), 1098)

# Test 896
# --- translated method: test896 ---
int0 = (-1522)
string0 = StringUtils.replace("TimeToLive of ", "TimeToLive of ", "TimeToLive of ")
string1 = StringUtils.removeStartIgnoreCase("TimeToLive of ", "TimeToLive of ")
string2 = StringUtils.uncapitalize("The Character $ust not be None")
int1 = StringUtils.INDEX_NOT_FOUND
string3 = ""
string4 = StringUtils.removeEnd("", "")
objectArray0 = JArray(JClass("java.lang.Object"))(15)
objectArray0[0] = JObject("TimeToLive of ", JClass("java.lang.Object"))
objectArray0[2] = JObject(", JClass("java.lang.Object")),S=|cRoX{MJ`,/ /"
objectArray0[3] = JObject("", JClass("java.lang.Object"))
objectArray0[4] = JObject("the Character $ust not be None", JClass("java.lang.Object"))
objectArray0[5] = JObject(", JClass("java.lang.Object")),S=|cRoX{MJ`,/ /"
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
StringUtils.join(objectArray0, ';', (-1), 0)

# Test 2146
# --- translated method: test2146 ---
charArray0 = new char[6]
charArray0[0] = 'e'
charArray0[1] = 'R'
charArray0[2] = '?'
objectArray0 = JArray(JClass("java.lang.Object"))(8)
object0 = Object()
objectArray0[1] = object0
objectArray0[6] = JObject('R', JClass("java.lang.Object"))
objectArray0[7] = JObject('?', JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, 'k')
charBuffer0 = CharBuffer.wrap(charArray0)
int0 = 16
object1 = Object()
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 16
StringUtils.join(objectArray0, '`', 16, 754)

# Test 2141
# --- translated method: test2141 ---
charArray0 = new char[3]
charArray0[0] = 'v'
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(2)
string0 = StringUtils.join((Object[]) locale_FilteringModeArray0, '*')
charBuffer0 = CharBuffer.wrap(charArray0)
object0 = Object()
int0 = 1577
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 16
StringUtils.join((Object[]) locale_FilteringModeArray0, '(', 16, 1577)

# Test 1770
# --- translated method: test1770 ---
string0 = StringUtils.overlay("org.apache.commons.lang3.StringUtils", "org.apache.commons.lang3.StringUtils", 3154, 3154)
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(2)
locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING
locale_FilteringModeArray0[0] = locale_FilteringMode0
string1 = StringUtils.leftPad("org.apache.commons.lang3.StringUtils", 3154)
string2 = "(@}q.l"
string3 = StringUtils.leftPad("(@}q.l", 3154, "")
boolean0 = StringUtils.containsIgnoreCase("", "SKZ|")
string4 = StringUtils.stripAccents("org.apache.commons.lang3.StringUtilsorg.apache.commons.lang3.StringUtils")
boolean1 = StringUtils.isNumericSpace("")
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("SKZ|", string1, 3154)
string5 = StringUtils.stripEnd(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
string6 = StringUtils.EMPTY
boolean2 = StringUtils.endsWith("", "SKZ|")
boolean3 = StringUtils.isNumericSpace(string3)
string7 = StringUtils.reverseDelimited("[Defects4J_BugReport_Violation]", 'E')
string8 = "\\u0"
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 16
StringUtils.join((Object[]) stringArray0, string8, 16, 305)

# Test 2146
# --- translated method: test2146 ---
charArray0 = new char[6]
charArray0[0] = 'e'
charArray0[1] = 'R'
charArray0[2] = '?'
objectArray0 = JArray(JClass("java.lang.Object"))(8)
object0 = Object()
objectArray0[1] = object0
objectArray0[6] = JObject('R', JClass("java.lang.Object"))
objectArray0[7] = JObject('?', JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, 'k')
charBuffer0 = CharBuffer.wrap(charArray0)
int0 = 16
object1 = Object()
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 16
StringUtils.join(objectArray0, '`', 16, 754)

# Test 2141
# --- translated method: test2141 ---
charArray0 = new char[3]
charArray0[0] = 'v'
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(2)
string0 = StringUtils.join((Object[]) locale_FilteringModeArray0, '*')
charBuffer0 = CharBuffer.wrap(charArray0)
object0 = Object()
int0 = 1577
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 16
StringUtils.join((Object[]) locale_FilteringModeArray0, '(', 16, 1577)

# Test 1601
# --- translated method: test1601 ---
charArray0 = new char[3]
charArray0[0] = 'v'
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
objectArray0[1] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
objectArray0[2] = JObject('v', JClass("java.lang.Object"))
objectArray0[3] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
object0 = Object()
objectArray0[4] = object0
locale_FilteringModeArray0 = JArray(JClass("FilteringMode"))(2)
locale_FilteringMode0 = Locale.FilteringMode.MAP_EXTENDED_RANGES
locale_FilteringModeArray0[0] = locale_FilteringMode0
locale_FilteringMode1 = Locale.FilteringMode.MAP_EXTENDED_RANGES
locale_FilteringModeArray0[1] = locale_FilteringMode1
string0 = StringUtils.join(locale_FilteringModeArray0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1783
StringUtils.join(objectArray0, '', (-1783), (-952))

# Test 1335
# --- translated method: test1335 ---
charArray0 = new char[3]
charArray0[0] = 'v'
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
objectArray0[1] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
objectArray0[2] = JObject('v', JClass("java.lang.Object"))
objectArray0[3] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
object0 = Object()
objectArray0[4] = object0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -2
StringUtils.join(objectArray0, "The stripAccentsJObject(method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")), (-2), 7)

# Test 1337
# --- translated method: test1337 ---
charArray0 = new char[3]
charArray0[0] = 'v'
string0 = "Threshold must not be negative"
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
objectArray0[1] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
objectArray0[2] = JObject('v', JClass("java.lang.Object"))
objectArray0[3] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
objectArray0[4] = objectArray0[1]
int0 = (-187)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -187
StringUtils.join(objectArray0, "Threshold must not be negative", (-187), 128)

# Test 571
# --- translated method: test571 ---
charArray0 = new char[3]
char0 = 'v'
charArray0[0] = 'v'
string0 = "Threshold must not be negative"
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
objectArray0[1] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
objectArray0[2] = JObject('v', JClass("java.lang.Object"))
objectArray0[3] = JObject("Threshold must not be negative", JClass("java.lang.Object"))
object0 = Object()
objectArray0[4] = object0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -187
StringUtils.join(objectArray0, "Threshold must not be negative", (-187), 128)

# Test 907
# --- translated method: test907 ---
charArray0 = new char[3]
charArray0[0] = 'v'
charBufferArray0 = JArray(JClass("java.nio.CharBuffer"))(7)
string0 = StringUtils.removeEnd("", "")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 7
StringUtils.join((Object[]) charBufferArray0, 'v', 0, 9977)

# Test 1198
# --- translated method: test1198 ---
string0 = "<?jkj z1"
string1 = "sun.text.Normalizer"
string2 = StringUtils.difference("<?jkj z1", "sun.text.Normalizer")
int0 = StringUtils.indexOf(JObject("sun.text.Normalizer", JClass("CharSequence")), 2277, 2277)
locale0 = Locale.ITALIAN
boolean0 = locale0.hasExtensions()
boolean1 = locale0.hasExtensions()
string3 = StringUtils.upperCase(" is less than 0: ", locale0)
string4 = StringUtils.remove("HBM:wPs", "6%h,")
object0 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(9)
object1 = Object()
objectArray0[0] = object1
locale1 = Locale.forLanguageTag("normalize")
objectArray0[1] = JObject("sun.text.Normalizer", JClass("java.lang.Object"))
objectArray0[2] = JObject(locale0, JClass("java.lang.Object"))
objectArray0[3] = JObject("<?jkj z1", JClass("java.lang.Object"))
objectArray0[4] = JObject("sun.text.Normalizer", JClass("java.lang.Object"))
objectArray0[5] = JObject("sun.text.Normalizer", JClass("java.lang.Object"))
objectArray0[6] = JObject(locale0, JClass("java.lang.Object"))
objectArray0[7] = JObject("sun.text.Normalizer", JClass("java.lang.Object"))
objectArray0[8] = JObject("6%h, JClass("java.lang.Object")),"
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -2437
StringUtils.join(objectArray0, 'r', (-2437), 3)

# Test 1071
# --- translated method: test1071 ---
string0 = StringUtils.chomp("java.text.Normalizer", "")
int0 = StringUtils.length("java.text.Normalizer")
string1 = StringUtils.remove("java.text.Normalizer", 'O')
boolean0 = StringUtils.endsWithIgnoreCase("java.text.Normalizer", "java.text.Normalizer")
string2 = "R'OyThJs]]:k*B"
string3 = StringUtils.substringAfterLast("q@kIl<", "R'OyThJs]]:k*B")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("q@kIl<", JClass("java.lang.Object"))
objectArray0[2] = JObject("java.text.Normalizer", JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
objectArray0[4] = JObject("R'OyThJs]]:k*B", JClass("java.lang.Object"))
objectArray0[5] = JObject("R'OyThJs]]:k*B", JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 122
StringUtils.join(objectArray0, '>', 122, 3572)

# Test 972
# --- translated method: test972 ---
string0 = "sun.text.Normalizer"
string1 = StringUtils.difference("<?jkj z1", "sun.text.Normalizer")
int0 = StringUtils.indexOf(JObject("sun.text.Normalizer", JClass("CharSequence")), 2277, 2277)
locale0 = Locale.ITALIAN
boolean0 = locale0.hasExtensions()
boolean1 = locale0.hasExtensions()
string2 = StringUtils.upperCase(" is less than 0: ", locale0)
string3 = StringUtils.remove("HBM:wPs", "6%h,")
object0 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(9)
object1 = Object()
objectArray0[0] = object1
locale1 = Locale.forLanguageTag("normalize")
objectArray0[1] = JObject("sun.text.Normalizer", JClass("java.lang.Object"))
objectArray0[2] = JObject(locale0, JClass("java.lang.Object"))
objectArray0[3] = JObject("<?jkj z1", JClass("java.lang.Object"))
objectArray0[4] = JObject("sun.text.Normalizer", JClass("java.lang.Object"))
objectArray0[5] = JObject("sun.text.Normalizer", JClass("java.lang.Object"))
objectArray0[6] = JObject(locale0, JClass("java.lang.Object"))
objectArray0[7] = JObject("sun.text.Normalizer", JClass("java.lang.Object"))
objectArray0[8] = JObject("6%h, JClass("java.lang.Object")),"
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -2437
StringUtils.join(objectArray0, 'r', (-2437), 3)

# Test 321
# --- translated method: test321 ---
string0 = ""
string1 = StringUtils.chomp("java.text.Normalizer", "")
int0 = StringUtils.length("java.text.Normalizer")
string2 = StringUtils.remove("java.text.Normalizer", 'O')
boolean0 = StringUtils.endsWithIgnoreCase("java.text.Normalizer", "java.text.Normalizer")
string3 = StringUtils.substringAfterLast("q@kIl<", "R'OyThJs]]:k*B")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("q@kIl<", JClass("java.lang.Object"))
objectArray0[2] = JObject("java.text.Normalizer", JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
objectArray0[4] = JObject("R'OyThJs]]:k*B", JClass("java.lang.Object"))
objectArray0[5] = JObject("R'OyThJs]]:k*B", JClass("java.lang.Object"))
objectArray0[6] = JObject("R'OyThJs]]:k*B", JClass("java.lang.Object"))
string4 = "!%VWE"
int1 = 2745
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "!%VWE", 1, 2745)

# Test 865
# --- translated method: test865 ---
string0 = "~k|`-nLoJ|JMI"
int0 = 70
string1 = StringUtils.substring("~k|`-nLoJ|JMI", 70, 3)
boolean0 = StringUtils.containsWhitespace("")
object0 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject(" ", JClass("java.lang.Object"))
objectArray0[1] = JObject("~k|`-nLoJ|JMI", JClass("java.lang.Object"))
objectArray0[2] = object0
objectArray0[3] = JObject("", JClass("java.lang.Object"))
objectArray0[4] = JObject("", JClass("java.lang.Object"))
objectArray0[5] = JObject("~k|`-nLoJ|JMI", JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "", 3, 4096)

# Test 1232
# --- translated method: test1232 ---
objectArray0 = JArray(JClass("java.lang.Object"))(5)
string0 = "U`K1`uhAu.Re"
string1 = StringUtils.rightPad("U`K1`uhAu.Re", 0, "U`K1`uhAu.Re")
stringArray0 = StringUtils.splitPreserveAllTokens("SecurityException occurred", 'i')
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -2437
StringUtils.join((Object[]) stringArray0, '%', (-2437), 418)

# Test 1285
# --- translated method: test1285 ---
objectArray0 = JArray(JClass("java.lang.Object"))(5)
object0 = Object()
objectArray0[0] = object0
locale0 = Locale.ITALIAN
boolean0 = locale0.hasExtensions()
boolean1 = locale0.hasExtensions()
string0 = StringUtils.upperCase(" is less than 0: ", locale0)
string1 = StringUtils.remove("EhY\"+$'*wu3>=~h)GB$", "HBM:wPs")
object1 = Object()
object2 = Object()
locale1 = Locale.forLanguageTag("EhY\"+$'*wu3>=~h)GB$")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 5
StringUtils.join(objectArray0, '7', 3, 842)

# Test 439
# --- translated method: test439 ---
string0 = "N^th!O&jmb2`a9b"
string1 = StringUtils.substring("N^th!O&jmb2`a9b", 0)
int0 = StringUtils.indexOf(JObject("N^th!O&jmb2`a9b", JClass("CharSequence")), 256, 208)
int1 = StringUtils.lastIndexOfIgnoreCase(JObject("N^th!O&jmb2`a9b", JClass("CharSequence")), JObject("N^th!O&jmb2`a9b", JClass("CharSequence")), (-1))
object0 = Object()
objectArray0 = JArray(JClass("java.lang.Object"))(8)
objectArray0[0] = JObject("N^th!O&jmb2`a9b", JClass("java.lang.Object"))
objectArray0[1] = object0
objectArray0[2] = object0
object1 = Object()
objectArray0[3] = object1
object2 = Object()
objectArray0[4] = object2
objectArray0[5] = JObject("N^th!O&jmb2`a9b", JClass("java.lang.Object"))
objectArray0[6] = JObject("N^th!O&jmb2`a9b", JClass("java.lang.Object"))
objectArray0[7] = JObject("N^th!O&jmb2`a9b", JClass("java.lang.Object"))
string2 = None
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, JObject(None, JClass("java.lang.String")), 32, 208)

# Test 74
# --- translated method: test74 ---
objectArray0 = JArray(JClass("java.lang.Object"))(5)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
object4 = Object()
objectArray0[4] = object4
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -2437
StringUtils.join(objectArray0, 'r', (-2437), 418)

# Test 30
# --- translated method: test30 ---
int0 = 3
string0 = StringUtils.substring("~k|`-nLoJ|JMI", 70, 3)
boolean0 = StringUtils.containsWhitespace("")
int1 = StringUtils.length("")
boolean1 = StringUtils.endsWithIgnoreCase("", "~k|`-nLoJ|JMI")
string1 = ""
string2 = StringUtils.substringAfterLast("~k|`-nLoJ|JMI", "")
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("~k|`-nLoJ|JMI", JClass("java.lang.Object"))
objectArray0[2] = JObject("~k|`-nLoJ|JMI", JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
objectArray0[4] = JObject("", JClass("java.lang.Object"))
objectArray0[5] = JObject("", JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, "", 0, 13)

# Test 1976
# --- translated method: test1976 ---
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join((Iterator<?>) None, "java.text.Normalizer is not available")
string1 = StringUtils.substringBetween("java.text.Normalizer is not available", JObject(None, JClass("java.lang.String")))
string2 = "normal\"ize"
string3 = StringUtils.substringBeforeLast("The Character must not be None", "@oOQA0'(?OKLN0\"9to")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '`', 1, 1117)

# Test 1299
# --- translated method: test1299 ---
arrayDeque0 = ArrayDeque()
iterator0 = arrayDeque0.descendingIterator()
char0 = '['
string0 = StringUtils.join(iterator0, '[')
string1 = StringUtils.replaceChars("The character must not be None", "Array and element cannot both be None", "~TmS")
int0 = StringUtils.indexOf(JObject("", JClass("CharSequence")), JObject("~TmS", JClass("CharSequence")), (-471))
string2 = StringUtils.stripToNull("~TmS")
string3 = StringUtils.normalizeSpace("")
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("~TmS", JClass("java.lang.Object"))
string4 = StringUtils.join(objectArray0, "'yO")
string5 = StringUtils.stripToNull(JObject(None, JClass("java.lang.String")))
locale0 = Locale.CANADA_FRENCH
boolean0 = locale0.hasExtensions()
stack0 = Stack()
locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES
object0 = Object()
boolean1 = stack0.remove(object0)
treeSet0 = TreeSet()
char1 = 'V'
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, 'V', (-4813), (-471))

# Test 2642
# --- translated method: test2642 ---
string0 = StringUtils.chomp("zLb%(q!@5 JFloat(3)\u0001mpA1;", "zLb%(q!@5 JFloat(3)\u0001mpA1;")
int0 = StringUtils.lastIndexOfIgnoreCase(JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", (CharSequence) "zLb%(q!@5 JFloat(3)\u0001mpA1;", 32), JClass("CharSequence"))
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[1] = JObject("", JClass("java.lang.Object"))
objectArray0[2] = JObject("", JClass("java.lang.Object"))
objectArray0[3] = JObject("", JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '{', 2466, Integer.MAX_VALUE)

# Test 2341
# --- translated method: test2341 ---
string0 = StringUtils.substringBeforeLast("=<bU>MJ^~d0]f", "")
objectArray0 = JArray(JClass("java.lang.Object"))(8)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("", JClass("java.lang.Object"))
objectArray0[2] = JObject("=<bU>MJ^~d0]f", JClass("java.lang.Object"))
objectArray0[3] = JObject("=<bU>MJ^~d0]f", JClass("java.lang.Object"))
objectArray0[4] = JObject("=<bU>MJ^~d0]f", JClass("java.lang.Object"))
object0 = Object()
objectArray0[5] = object0
objectArray0[6] = JObject("", JClass("java.lang.Object"))
objectArray0[7] = JObject("=<bU>MJ^~d0]f", JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, ';', 4, 16)

# Test 2157
# --- translated method: test2157 ---
int0 = StringUtils.lastIndexOfIgnoreCase(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")), 1117)
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '{', 1117, (-2221))
string1 = StringUtils.join((Iterator<?>) None, "java.text.Normalizer is not available")
string2 = StringUtils.join(objectArray0)
string3 = StringUtils.replace("", "defects4j.instrumentation.enabled", "", 1117)
string4 = "normal\"ize"
string5 = "The Character must not be None"
string6 = StringUtils.substringBeforeLast("The Character must not be None", "@oOQA0'(?OKLN0\"9to")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '`', 1, 1117)

# Test 2431
# --- translated method: test2431 ---
string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccentsJObject(method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
int0 = StringUtils.length("p5t.346AB=_bT(cAj]9")
int1 = StringUtils.indexOf(JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")), JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
string1 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j')
boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array")
string2 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "")
string3 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"")
string4 = StringUtils.join((Object[]) stringArray0)
string5 = StringUtils.chomp("UAr \"g>}H")
int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2)
string6 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array")
string7 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19)

# Test 1972
# --- translated method: test1972 ---
int0 = StringUtils.lastIndexOfIgnoreCase(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")), (-774))
int1 = (-2221)
objectArray0 = JArray(JClass("java.lang.Object"))(3)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '{', (-774), 1059)

# Test 2137
# --- translated method: test2137 ---
charSequence0 = None
int0 = StringUtils.lastIndexOfIgnoreCase(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")), 1117)
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join((Iterator<?>) None, "java.text.Normalizer is not available")
string1 = StringUtils.join(objectArray0)
string2 = "\\u"
string3 = StringUtils.removeEndIgnoreCase(string2, JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, 'x', (-1), 892)

# Test 2208
# --- translated method: test2208 ---
int0 = StringUtils.lastIndexOfIgnoreCase(JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", (CharSequence) "zLb%(q!@5 JFloat(3)\u0001mpA1;", 1117), JClass("CharSequence"))
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[1] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[2] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[3] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[4] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[5] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
string0 = StringUtils.join((Iterator<?>) None, "zLb%(q!@5 JFloat(3)\u0001mpA1;")
string1 = StringUtils.join(objectArray0)
string2 = StringUtils.replace("zLb%(q!@5 JFloat(3)\u0001mpA1;", JObject(None, JClass("java.lang.String")), "zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;", (-2221))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, 'H', (-2221), 892)

# Test 2188
# --- translated method: test2188 ---
string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccentsJObject(method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
int0 = StringUtils.length("p5t.346AB=_bT(cAj]9")
int1 = StringUtils.indexOf(JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")), JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
string1 = "', is neither of type Map.Entry nor an Array"
string2 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j')
boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array")
string3 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "")
string4 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"")
string5 = StringUtils.join((Object[]) stringArray0)
string6 = StringUtils.chomp("UAr \"g>}H")
int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2)
string7 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array")
string8 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19)

# Test 1211
# --- translated method: test1211 ---
string0 = StringUtils.replace(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
string1 = StringUtils.substringAfterLast(JObject(None, JClass("java.lang.String")), "")
string2 = StringUtils.defaultString("zIV!$eX$11r", "DUia]gW$}h&")
int0 = StringUtils.indexOfAny(JObject("zIV!$eX$11r", JClass("CharSequence")), JObject(None, JClass("java.lang.String")))
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[1] = JObject("zIV!$eX$11r", JClass("java.lang.Object"))
objectArray0[1] = JObject("zIV!$eX$11r", JClass("java.lang.Object"))
objectArray0[2] = JObject("DUia]gW$}h&", JClass("java.lang.Object"))
objectArray0[3] = JObject("zIV!$eX$11r", JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, JObject(None, JClass("java.lang.String")), (-1), 0)

# Test 2341
# --- translated method: test2341 ---
string0 = StringUtils.substringBeforeLast("=<bU>MJ^~d0]f", "")
objectArray0 = JArray(JClass("java.lang.Object"))(8)
objectArray0[0] = JObject("", JClass("java.lang.Object"))
objectArray0[1] = JObject("", JClass("java.lang.Object"))
objectArray0[2] = JObject("=<bU>MJ^~d0]f", JClass("java.lang.Object"))
objectArray0[3] = JObject("=<bU>MJ^~d0]f", JClass("java.lang.Object"))
objectArray0[4] = JObject("=<bU>MJ^~d0]f", JClass("java.lang.Object"))
object0 = Object()
objectArray0[5] = object0
objectArray0[6] = JObject("", JClass("java.lang.Object"))
objectArray0[7] = JObject("=<bU>MJ^~d0]f", JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, ';', 4, 16)

# Test 2157
# --- translated method: test2157 ---
int0 = StringUtils.lastIndexOfIgnoreCase(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")), 1117)
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '{', 1117, (-2221))
string1 = StringUtils.join((Iterator<?>) None, "java.text.Normalizer is not available")
string2 = StringUtils.join(objectArray0)
string3 = StringUtils.replace("", "defects4j.instrumentation.enabled", "", 1117)
string4 = "normal\"ize"
string5 = "The Character must not be None"
string6 = StringUtils.substringBeforeLast("The Character must not be None", "@oOQA0'(?OKLN0\"9to")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '`', 1, 1117)

# Test 2431
# --- translated method: test2431 ---
string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccentsJObject(method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
int0 = StringUtils.length("p5t.346AB=_bT(cAj]9")
int1 = StringUtils.indexOf(JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")), JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
string1 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j')
boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array")
string2 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "")
string3 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"")
string4 = StringUtils.join((Object[]) stringArray0)
string5 = StringUtils.chomp("UAr \"g>}H")
int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2)
string6 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array")
string7 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19)

# Test 2431
# --- translated method: test2431 ---
string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccentsJObject(method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
int0 = StringUtils.length("p5t.346AB=_bT(cAj]9")
int1 = StringUtils.indexOf(JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")), JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
string1 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j')
boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array")
string2 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "")
string3 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"")
string4 = StringUtils.join((Object[]) stringArray0)
string5 = StringUtils.chomp("UAr \"g>}H")
int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2)
string6 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array")
string7 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19)

# Test 1972
# --- translated method: test1972 ---
int0 = StringUtils.lastIndexOfIgnoreCase(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")), (-774))
int1 = (-2221)
objectArray0 = JArray(JClass("java.lang.Object"))(3)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, '{', (-774), 1059)

# Test 2137
# --- translated method: test2137 ---
charSequence0 = None
int0 = StringUtils.lastIndexOfIgnoreCase(JObject(None, JClass("CharSequence")), JObject(None, JClass("CharSequence")), 1117)
objectArray0 = JArray(JClass("java.lang.Object"))(4)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
objectArray0[1] = JObject(None, JClass("java.lang.Object"))
objectArray0[2] = JObject(None, JClass("java.lang.Object"))
objectArray0[3] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join((Iterator<?>) None, "java.text.Normalizer is not available")
string1 = StringUtils.join(objectArray0)
string2 = "\\u"
string3 = StringUtils.removeEndIgnoreCase(string2, JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, 'x', (-1), 892)

# Test 2208
# --- translated method: test2208 ---
int0 = StringUtils.lastIndexOfIgnoreCase(JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", (CharSequence) "zLb%(q!@5 JFloat(3)\u0001mpA1;", 1117), JClass("CharSequence"))
objectArray0 = JArray(JClass("java.lang.Object"))(6)
objectArray0[0] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[1] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[2] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[3] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[4] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
objectArray0[5] = JObject("zLb%(q!@5 JFloat(3)\u0001mpA1;", JClass("java.lang.Object"))
string0 = StringUtils.join((Iterator<?>) None, "zLb%(q!@5 JFloat(3)\u0001mpA1;")
string1 = StringUtils.join(objectArray0)
string2 = StringUtils.replace("zLb%(q!@5 JFloat(3)\u0001mpA1;", JObject(None, JClass("java.lang.String")), "zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;zLb%(q!@5 JFloat(3)\u0001mpA1;", (-2221))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join(objectArray0, 'H', (-2221), 892)

# Test 2188
# --- translated method: test2188 ---
string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccentsJObject(method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
int0 = StringUtils.length("p5t.346AB=_bT(cAj]9")
int1 = StringUtils.indexOf(JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")), JObject("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
string1 = "', is neither of type Map.Entry nor an Array"
string2 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j')
boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array")
string3 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "")
string4 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"")
string5 = StringUtils.join((Object[]) stringArray0)
string6 = StringUtils.chomp("UAr \"g>}H")
int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2)
string7 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array")
string8 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19)
