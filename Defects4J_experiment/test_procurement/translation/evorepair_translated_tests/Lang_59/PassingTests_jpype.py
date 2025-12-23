# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_59\PassingTests.java

from java.io import File
from java.io import Reader
from java.io import Writer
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
from java.util import Iterator
from java.util import LinkedList
from java.util import List
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from java.util.stream import IntStream
from org.apache.commons.lang.text import StrBuilder
from org.apache.commons.lang.text import StrMatcher
from org.apache.commons.lang.text import StrTokenizer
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

# Test 12542
# --- translated method: test12542 ---
int0 = (-1514)
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
int1 = 27
int2 = 2662
strBuilder2 = StrBuilder(2662)
char0 = 'O'
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
int3 = 101
strBuilder3 = StrBuilder(27)
strBuilder4 = strBuilder3.appendFixedWidthPadRight(object0, 27, 'O')

# Test 12299
# --- translated method: test12299 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder5 = strBuilder4.replaceFirst("IO*suWeWX-n,A.rG6d", "end < start")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
char0 = 'g'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')

# Test 10849
# --- translated method: test10849 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
string0 = "StrTokenizer"
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
stringBuffer0 = StringBuffer()
strBuilder6 = strBuilder5.append(stringBuffer0)
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
char0 = 'g'
strMatcher_NoMatcher0 = NoMatcher()
strBuilder7 = StrBuilder("-m3W`2~fKDno.o")
int0 = 381
strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g')

# Test 9747
# --- translated method: test9747 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
string0 = "StrTokenizer"
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
char0 = 'g'
charArray0 = new char[0]
strMatcher_NoMatcher0 = NoMatcher()
strBuilder6 = StrBuilder(27)
int0 = 381
strBuilder7 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g')

# Test 2938
# --- translated method: test2938 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
char0 = '6'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')

# Test 764
# --- translated method: test764 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder1 = strBuilder0.append(JLong(1752))
strBuilder2 = strBuilder0.trim()
strBuilder3 = strBuilder2.append('~')
int0 = 12
string0 = strBuilder1.leftString(12)
string1 = strBuilder1.toString()
strBuilder4 = strBuilder0.deleteFirst("java.vm.version")
string2 = strBuilder1.toString()
boolean0 = strBuilder4.contains("")
object0 = Object()
strBuilder5 = strBuilder1.appendFixedWidthPadRight(object0, 12, 'F')

# Test 416
# --- translated method: test416 ---
int0 = 10
strBuilder0 = StrBuilder(10)
strBuilder1 = strBuilder0.appendNull()
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
strBuilder4 = strBuilder1.append('~')
string0 = strBuilder0.toString()
strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher")
string1 = strBuilder5.toString()
boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher")
object0 = Object()
strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F')

# Test 76
# --- translated method: test76 ---
string0 = "pOh_8"
strBuilder0 = StrBuilder("pOh_8")
strBuilder1 = strBuilder0.setNullText("pOh_8")
strBuilder2 = strBuilder1.append(JLong(0))
int0 = (-1391)
char0 = 'Z'
strBuilder3 = strBuilder1.appendFixedWidthPadRight((-1391), (-1391), 'Z')

# Test 16348
# --- translated method: test16348 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-2958), (-2958), '^')
int0 = 23
strBuilder2 = strBuilder0.appendFixedWidthPadRight((-729), 23, '^')

# Test 16414
# --- translated method: test16414 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')

# Test 16372
# --- translated method: test16372 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder4 = strBuilder1.appendFixedWidthPadLeft((-50), (-3151), '3')
object0 = strBuilder_StrBuilderTokenizer0.clone()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
strBuilder5 = StrBuilder(48)
strBuilder6 = StrBuilder(2424)
int0 = 15
char0 = '!'
strBuilder7 = strBuilder2.appendFixedWidthPadRight(15, 15, '!')

# Test 9650
# --- translated method: test9650 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
strBuilder4 = StrBuilder(48)
strBuilder5 = StrBuilder(2424)
int0 = 15
strBuilder6 = strBuilder2.appendFixedWidthPadRight(15, 15, '!')
strBuilder_StrBuilderTokenizer1 = JObject(strBuilder_StrBuilderTokenizer0.clone(), JClass("StrBuilderTokenizer"))
strBuilder7 = strBuilder6.appendFixedWidthPadRight(15, 277, '!')

# Test 262
# --- translated method: test262 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = strBuilder0.replaceAll("StrTokenizer", "aBgKG[")
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.replaceAll("", "aBgKG[")
strBuilder4 = strBuilder0.setNullText("aBgKG[")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strMatcher1 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher1)
strMatcher_NoMatcher0 = NoMatcher()
strBuilder5 = StrBuilder(46)
strBuilder6 = strBuilder3.appendFixedWidthPadRight(4, 4, '\"')

# Test 153
# --- translated method: test153 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("", "")
strBuilder4 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strBuilder_StrBuilderTokenizer1 = JObject(strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0), JClass("StrBuilderTokenizer"))
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')

# Test 39
# --- translated method: test39 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
stringBuffer0 = StringBuffer()
strBuilder6 = strBuilder5.append(stringBuffer0)
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strMatcher_NoMatcher0 = NoMatcher()
strBuilder7 = StrBuilder("-m3W`2~fKDno.o")
strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g')

# Test 778
# --- translated method: test778 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
string0 = strBuilder1.leftString((-924))
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
string1 = strBuilder0.leftString((-2175))
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder((-5438))
strBuilder5 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), (-5438), '@')
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
charArray0 = new char[4]
charArray0[0] = 'w'
charArray0[1] = 'M'
charArray0[2] = 'T'
charArray0[3] = 'a'
strBuilder6 = strBuilder0.append(charArray0)
object0 = strBuilder_StrBuilderTokenizer0.clone()
object1 = Object()
strBuilder7 = StrBuilder(4466)
strBuilder8 = StrBuilder("")
strBuilder9 = strBuilder8.appendFixedWidthPadRight(object0, 0, '[')
int0 = strBuilder1.length()
object2 = Object()
strBuilder10 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder2, JClass("java.lang.Object")), 0, '<')

# Test 169
# --- translated method: test169 ---
strBuilder0 = StrBuilder("DC07;GZyBoPV_5=0s")
int0 = (-631)
strBuilder1 = StrBuilder((-631))
char0 = 'x'
strBuilder2 = strBuilder1.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), (-44), 'x')

# Test 2083
# --- translated method: test2083 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher()
int0 = strBuilder3.indexOf(strMatcher0)
strBuilder_StrBuilderTokenizer1 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer1.clone()
boolean0 = strBuilder_StrBuilderTokenizer1.isEmptyTokenAsNull()
object1 = Object()
charArray0 = new char[1]
charArray0[0] = 'z'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder4 = StrBuilder((-1832))
strBuilder5 = strBuilder4.appendFixedWidthPadRight(2082, 473, 'x')
object2 = Object()
strBuilder6 = StrBuilder((-1766))
strBuilder7 = StrBuilder()
strBuilder8 = StrBuilder(3)
strBuilder9 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder8, JClass("java.lang.Object")), (-1832), '?')

# Test 1959
# --- translated method: test1959 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')

# Test 1871
# --- translated method: test1871 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
stringBuffer0 = StringBuffer()
strBuilder6 = strBuilder5.append(stringBuffer0)
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strMatcher_NoMatcher0 = NoMatcher()
strBuilder7 = StrBuilder("-m3W`2~fKDno.o")
strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g')

# Test 2404
# --- translated method: test2404 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = StrBuilder()
strBuilder1.size = JInt('I')
strBuilder2 = StrBuilder("")
strBuilder2.size = (-1176)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
object1 = Object()
strBuilder3 = StrBuilder(528)
strBuilder4 = strBuilder3.appendFixedWidthPadRight(object0, 15, 'I')

# Test 2028
# --- translated method: test2028 ---
strBuilder0 = StrBuilder(5)
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-')

# Test 1106
# --- translated method: test1106 ---
strBuilder0 = StrBuilder(5)
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-')

# Test 57
# --- translated method: test57 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = strBuilder0.appendNull()
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
strBuilder4 = strBuilder1.append('~')
string0 = strBuilder0.toString()
strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher")
string1 = strBuilder5.toString()
boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher")
object0 = Object()
strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F')

# Test 2945
# --- translated method: test2945 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
strBuilder1.size = JInt('I')
strBuilder2 = StrBuilder("")
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder4 = strBuilder2.replaceAll("5.0", "")
strBuilder5 = strBuilder3.setNullText("")
strBuilder6 = StrBuilder(73)
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder7 = strBuilder3.appendFixedWidthPadRight(object0, 73, 'Y')

# Test 980
# --- translated method: test980 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object1 = Object()
strBuilder3 = StrBuilder((-635))
strMatcher_NoMatcher0 = NoMatcher()
strBuilder4 = StrBuilder("end < start")
strBuilder5 = strBuilder2.appendFixedWidthPadRight(381, 48, '0')

# Test 946
# --- translated method: test946 ---
strBuilder0 = StrBuilder()
object0 = Object()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(object0, 108, 'Y')

# Test 57
# --- translated method: test57_dup1 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = strBuilder0.appendNull()
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
strBuilder4 = strBuilder1.append('~')
string0 = strBuilder0.toString()
strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher")
string1 = strBuilder5.toString()
boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher")
object0 = Object()
strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F')

# Test 39
# --- translated method: test39_dup1 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
stringBuffer0 = StringBuffer()
strBuilder6 = strBuilder5.append(stringBuffer0)
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strMatcher_NoMatcher0 = NoMatcher()
strBuilder7 = StrBuilder("-m3W`2~fKDno.o")
strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g')

# Test 2319
# --- translated method: test2319 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string0 = "=_@Qzpe4\"R18\"+B2"
strBuilder4 = StrBuilder("=_@Qzpe4\"R18\"+B2")
int0 = 3413
strBuilder5 = StrBuilder(3413)
strBuilder6 = StrBuilder(3413)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(JObject(strBuilder5, JClass("java.lang.Object")), 5, ';')

# Test 1022
# --- translated method: test1022 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')

# Test 2014
# --- translated method: test2014 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder4 = strBuilder1.setNullText("")
stringBuffer0 = StringBuffer()
strBuilder5 = strBuilder4.append(stringBuffer0)
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strMatcher_NoMatcher0 = NoMatcher()
strBuilder6 = StrBuilder("-m3W`2~fKDno.o")
strBuilder7 = strBuilder4.appendFixedWidthPadRight(381, 1341, 'g')

# Test 1704
# --- translated method: test1704 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder4 = StrBuilder("=_@Qzpe4\"R18\"+B2")
int0 = 3413
strBuilder5 = StrBuilder(3413)
strBuilder6 = StrBuilder(3413)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(JObject(strBuilder5, JClass("java.lang.Object")), 5, ';')

# Test 2113
# --- translated method: test2113 ---
strBuilder0 = StrBuilder("~")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("~", "~")
strBuilder4 = strBuilder1.setNullText("~")
strTokenizer0 = strBuilder4.asTokenizer()
strBuilder5 = strBuilder0.setNullText("Invalid offset: ")
strBuilder_StrBuilderTokenizer0 = strBuilder5.StrBuilderTokenizer()
int0 = 2296
char0 = '$'
strBuilder6 = strBuilder0.appendFixedWidthPadRight(2296, 2296, '$')

# Test 2180
# --- translated method: test2180 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
int0 = (-1153)
char0 = 'U'
strBuilder3 = strBuilder2.appendFixedWidthPadRight((-1153), 1468, 'U')
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder4 = StrBuilder("os.version")
int1 = 3413
strBuilder5 = StrBuilder(1468)
strBuilder6 = StrBuilder(1484)
strBuilder7 = strBuilder3.appendFixedWidthPadRight(JObject(strBuilder5, JClass("java.lang.Object")), 1468, '5')

# Test 2428
# --- translated method: test2428 ---
strBuilder0 = StrBuilder("~")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("~", "~")
strBuilder4 = strBuilder1.setNullText("~")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder5 = strBuilder1.appendFixedWidthPadRight(27, 27, '-')

# Test 555
# --- translated method: test555 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = strBuilder0.appendFixedWidthPadRight(JObject(None, JClass("java.lang.Object")), 10, '?')

# Test 154
# --- translated method: test154 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')

# Test 57
# --- translated method: test57_dup2 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = strBuilder0.appendNull()
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
strBuilder4 = strBuilder1.append('~')
string0 = strBuilder0.toString()
strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher")
string1 = strBuilder5.toString()
boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher")
object0 = Object()
strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F')

# Test 39
# --- translated method: test39_dup2 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
stringBuffer0 = StringBuffer()
strBuilder6 = strBuilder5.append(stringBuffer0)
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strMatcher_NoMatcher0 = NoMatcher()
strBuilder7 = StrBuilder("-m3W`2~fKDno.o")
strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g')

# Test 635
# --- translated method: test635 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')

# Test 631
# --- translated method: test631 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')

# Test 523
# --- translated method: test523 ---
strBuilder0 = StrBuilder(5)
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-')

# Test 139
# --- translated method: test139 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')

# Test 57
# --- translated method: test57_dup3 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = strBuilder0.appendNull()
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
strBuilder4 = strBuilder1.append('~')
string0 = strBuilder0.toString()
strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher")
string1 = strBuilder5.toString()
boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher")
object0 = Object()
strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F')

# Test 39
# --- translated method: test39_dup3 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
stringBuffer0 = StringBuffer()
strBuilder6 = strBuilder5.append(stringBuffer0)
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strMatcher_NoMatcher0 = NoMatcher()
strBuilder7 = StrBuilder("-m3W`2~fKDno.o")
strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g')

# Test 3445
# --- translated method: test3445 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder0.trim()
strBuilder3 = strBuilder2.append('a')
string0 = strBuilder1.toString()
strBuilder4 = strBuilder1.deleteFirst("user.region")
string1 = strBuilder0.toString()
boolean0 = strBuilder3.contains("user.region")
object0 = Object()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object1 = strBuilder_StrBuilderTokenizer0.cloneReset()
strBuilder5 = strBuilder1.appendFixedWidthPadRight(object1, 10009, 'a')

# Test 1424
# --- translated method: test1424 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder(27)
strBuilder8 = StrBuilder(1796)
strBuilder9 = strBuilder8.appendFixedWidthPadRight(JObject(strBuilder3, JClass("java.lang.Object")), 1796, 'm')
strBuilder10 = StrBuilder()
strBuilder11 = strBuilder10.deleteFirst(JObject(None, JClass("java.lang.String")))
strBuilder12 = strBuilder1.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 1796, '_')

# Test 2452
# --- translated method: test2452 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')

# Test 3389
# --- translated method: test3389 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')

# Test 2997
# --- translated method: test2997 ---
strBuilder0 = StrBuilder("~")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("~", "~")
strBuilder4 = strBuilder1.setNullText("~")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
int0 = 380
strBuilder5 = StrBuilder(380)
int1 = 111
strTokenizer0 = StrTokenizer.getCSVInstance("+B_.Xeo7N}6n1~err")
char0 = '+'
strBuilder6 = strBuilder4.appendFixedWidthPadRight(JObject(None, JClass("java.lang.Object")), 111, '+')

# Test 460
# --- translated method: test460 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder0.replaceAll("Solaris", "org.apache.commons.lang.SystemUtils")
strBuilder3 = strBuilder0.setNullText("")
strBuilder4 = StrBuilder("")
strBuilder5 = StrBuilder(0)
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.next()
strBuilder_StrBuilderTokenizer1 = strBuilder1.StrBuilderTokenizer()
object1 = strBuilder_StrBuilderTokenizer1.clone()
strBuilder6 = strBuilder2.appendFixedWidthPadRight(object1, 0, 'j')

# Test 259
# --- translated method: test259 ---
strBuilder0 = StrBuilder(101)
string0 = strBuilder0.leftString(48)
strBuilder1 = strBuilder0.replaceAll("", "-F;_+_=CFoh,`V")
strBuilder2 = strBuilder1.setNullText("")
strBuilder3 = StrBuilder()
strBuilder4 = StrBuilder((-2161))
strBuilder5 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 48, '')

# Test 221
# --- translated method: test221 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder((-5438))
strBuilder5 = strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), (-5438), '@')
strBuilder6 = strBuilder0.appendFixedWidthPadRight(1, 10, '/')

# Test 57
# --- translated method: test57_dup4 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = strBuilder0.appendNull()
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
strBuilder4 = strBuilder1.append('~')
string0 = strBuilder0.toString()
strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher")
string1 = strBuilder5.toString()
boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher")
object0 = Object()
strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F')

# Test 39
# --- translated method: test39_dup4 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
stringBuffer0 = StringBuffer()
strBuilder6 = strBuilder5.append(stringBuffer0)
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strMatcher_NoMatcher0 = NoMatcher()
strBuilder7 = StrBuilder("-m3W`2~fKDno.o")
strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g')

# Test 16716
# --- translated method: test16716 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(26, 26, 'g')

# Test 14950
# --- translated method: test14950 ---
strBuilder0 = StrBuilder()
char0 = 'E'
strBuilder1 = strBuilder0.appendFixedWidthPadRight(53, 1780, 'g')
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder2.appendFixedWidthPadRight(53, 1780, '')

# Test 1125
# --- translated method: test1125 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = 989
strBuilder_StrBuilderReader0.mark(989)
int1 = strBuilder_StrBuilderReader0.read()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(989, 3, '9')

# Test 468
# --- translated method: test468 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.trim()
int0 = strBuilder0.length()
strBuilder2 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder1, JClass("java.lang.Object")), (-2025), '}')

# Test 153
# --- translated method: test153_dup1 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.trim()
int0 = strBuilder0.length()
charArray0 = new char[7]
charArray0[0] = '!'
charArray0[1] = 'Q'
charArray0[2] = '['
charArray0[3] = ';'
charArray0[4] = '}'
strBuilder2 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder1, JClass("java.lang.Object")), 0, 'V')

# Test 30
# --- translated method: test30_dup3 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = 989
strBuilder_StrBuilderReader0.mark(989)
int1 = strBuilder_StrBuilderReader0.read()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(989, 3, '9')

# Test 1705
# --- translated method: test1705 ---
strBuilder0 = StrBuilder(2)
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-888), (-888), '6')
strBuilder2 = strBuilder1.appendFixedWidthPadRight((-1), (-1), '|')

# Test 523
# --- translated method: test523_dup1 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(26, 26, 'g')
strBuilder2 = strBuilder0.trim()
strBuilder3 = strBuilder2.appendFixedWidthPadRight((-1), (-1), '\"')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
charArray0 = new char[8]
charArray0[1] = 'g'
charArray0[2] = 'g'
charArray0[3] = 'g'
charArray0[4] = 'g'
strBuilder4 = strBuilder1.appendFixedWidthPadRight(116, 116, 'g')
strBuilder5 = strBuilder1.appendFixedWidthPadRight(116, (-967), '\u0000')

# Test 132
# --- translated method: test132 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(26, 26, 'g')
strBuilder2 = strBuilder0.trim()
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
charArray0 = new char[8]
charArray0[0] = 'g'
charArray0[1] = 'g'
charArray0[2] = 'g'
charArray0[3] = 'g'
charArray0[4] = 'g'
charArray0[5] = 'g'
charArray0[6] = 'g'
charArray0[7] = 'g'
int0 = strMatcher0.isMatch(charArray0, (-2978), (-2978), 2)
int1 = strBuilder2.indexOf(strMatcher0, (-737))
strBuilder3 = strBuilder0.appendNewLine()
strBuilder4 = strBuilder1.appendFixedWidthPadRight(683, 27, '\\')

# Test 9508
# --- translated method: test9508 ---
strBuilder0 = StrBuilder("ERe\"y7V@~ =r5A'3Yt+")
int0 = 0
strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 3810, 'p')
strBuilder2 = strBuilder0.appendFixedWidthPadRight(0, 2258, 'p')

# Test 12425
# --- translated method: test12425 ---
strBuilder0 = StrBuilder("ERe\"y7V@~ =r5A'3Yt+")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 3810, 'p')
strBuilder2 = strBuilder0.appendFixedWidthPadRight(0, 2258, 'p')
strMatcher0 = StrMatcher.doubleQuoteMatcher()
strMatcher1 = StrMatcher.stringMatcher("")
strBuilder3 = strBuilder2.append(JFloat(0.0))
strBuilder4 = strBuilder2.appendPadding((-2552), 'p')
strBuilder5 = StrBuilder((-1130))
strBuilder6 = StrBuilder(0)
strMatcher2 = StrMatcher.charMatcher('p')
strBuilder7 = strBuilder4.deleteFirst(strMatcher0)
strBuilder8 = StrBuilder("ERe\"y7V@~ =r5A'3Yt+")
strBuilder9 = StrBuilder()
strBuilder10 = StrBuilder("")
strBuilder_StrBuilderReader0 = strBuilder3.StrBuilderReader()
object0 = Object()
strBuilder11 = strBuilder7.appendFixedWidthPadRight(JObject(strBuilder10, JClass("java.lang.Object")), 0, 'i')

# Test 6057
# --- translated method: test6057 ---
strBuilder0 = StrBuilder("ERe\"y7V@~ =r5A'3Yt+")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 3810, 'p')
strBuilder2 = strBuilder0.appendFixedWidthPadRight(0, 2258, 'p')

# Test 1410
# --- translated method: test1410 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(26, 26, 'G')

# Test 13835
# --- translated method: test13835 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder(1140)
string0 = strBuilder0.rightString(1140)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder2 = strBuilder0.appendFixedWidthPadRight((-44), (-44), ';')
string1 = strBuilder2.midString(0, 16)
strBuilder3 = strBuilder1.append("")
strBuilder4 = strBuilder0.append(JFloat((-44)))
strBuilder5 = StrBuilder((-3092))
strBuilder6 = strBuilder5.setNewLineText(JObject(None, JClass("java.lang.String")))
strBuilder7 = StrBuilder((-3092))
charArray0 = new char[1]
charArray0[0] = ';'
strBuilder8 = strBuilder1.append(charArray0)
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder9 = strBuilder7.deleteFirst(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")))
stringBuffer1 = StringBuffer()
intStream0 = stringBuffer0.chars()
strBuilder10 = StrBuilder("")
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder11 = strBuilder8.appendFixedWidthPadRight(object0, 19, 'i')

# Test 6407
# --- translated method: test6407 ---
strBuilder0 = StrBuilder(44)
stringBuffer0 = StringBuffer()
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.appendFixedWidthPadRight((-2345), 44, '(')

# Test 2994
# --- translated method: test2994 ---
strBuilder0 = StrBuilder()
stringBuffer0 = StringBuffer()
strBuilder1 = strBuilder0.append(stringBuffer0)
stringBuffer1 = stringBuffer0.reverse()
strBuilder2 = strBuilder0.appendFixedWidthPadRight_original(stringBuffer0, 57, '(')
strBuilder_StrBuilderReader0 = strBuilder1.StrBuilderReader()
boolean0 = strBuilder_StrBuilderReader0.markSupported()
writer0 = strBuilder1.asWriter()
strBuilder3 = strBuilder2.appendFixedWidthPadRight(JObject(stringBuffer0, JClass("java.lang.Object")), (-2226), '4')

# Test 2490
# --- translated method: test2490 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder1 = strBuilder0.deleteAll('u')
int0 = (-2272)
strBuilder2 = strBuilder0.appendFixedWidthPadRight((-2272), 9, 'u')

# Test 2018
# --- translated method: test2018 ---
int0 = 44
strBuilder0 = StrBuilder(44)
stringBuffer0 = StringBuffer()
strBuilder1 = strBuilder0.append(stringBuffer0)
char0 = '('
strBuilder2 = strBuilder0.appendFixedWidthPadRight((-2345), 44, '(')

# Test 72
# --- translated method: test72 ---
string0 = "org.apache.commons.lang.text.StrBuilder$StrBuilderReader"
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
char0 = 'u'
strBuilder1 = strBuilder0.deleteAll('u')
char1 = 'w'
strBuilder2 = strBuilder0.appendFixedWidthPadRight(Integer.MAX_VALUE, (-2272), 'w')

# Test 1742
# --- translated method: test1742 ---
strBuilder0 = StrBuilder(5)
string0 = strBuilder0.leftString(32)
strBuilder1 = strBuilder0.append("")
int0 = 2011
strBuilder2 = strBuilder1.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 2011, '\"')
strBuilder3 = strBuilder0.deleteAll('\"')
strBuilder4 = StrBuilder("")
strBuilder5 = strBuilder4.appendFixedWidthPadRight(1170, 108, '\"')

# Test 1140
# --- translated method: test1140 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
strBuilder1 = strBuilder0.append((char[]) None)
int0 = 4
string0 = strBuilder0.rightString(4)
strBuilder2 = strBuilder1.replaceFirst("wb/z^JWckt~@Beb(s", JObject(None, JClass("java.lang.String")))
strBuilder3 = strBuilder0.appendFixedWidthPadRight(4, 4, 't')

# Test 774
# --- translated method: test774 ---
strBuilder0 = StrBuilder()
string0 = strBuilder0.leftString(32)
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder1.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), (-1372), '\"')

# Test 46
# --- translated method: test46 ---
strBuilder0 = StrBuilder(5)
string0 = strBuilder0.leftString(32)
strBuilder1 = strBuilder0.append("")
strBuilder2 = strBuilder1.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 2011, '\"')

# Test 34357
# --- translated method: test34357 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.replaceFirst(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 5, '3')

# Test 16858
# --- translated method: test16858 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 5, '3')

# Test 922
# --- translated method: test922 ---
strBuilder0 = StrBuilder(0)
string0 = strBuilder0.leftString((-3453))
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.appendFixedWidthPadRight(JObject("", JClass("java.lang.Object")), 32, 'd')

# Test 85
# --- translated method: test85 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder1 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder2 = strBuilder1.trim()
string0 = strBuilder_StrBuilderTokenizer0.nextToken()
writer0 = strBuilder_StrBuilderWriter0.append(JObject(None, JClass("CharSequence")))
strBuilder_StrBuilderWriter0.close()
strBuilder3 = strBuilder0.append((-2703))
string1 = strBuilder0.substring(0)
strMatcher0 = StrMatcher.doubleQuoteMatcher()
strBuilder4 = strBuilder3.deleteFirst(strMatcher0)
strBuilder5 = strBuilder3.appendFixedWidthPadRight((-3687), (-3687), ')')

# Test 54
# --- translated method: test54 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
strBuilder1 = strBuilder0.append((char[]) None)
string0 = strBuilder0.rightString(4)
strBuilder2 = strBuilder1.replaceFirst("wb/z^JWckt~@Beb(s", JObject(None, JClass("java.lang.String")))
strBuilder3 = strBuilder0.appendFixedWidthPadRight(4, 4, 't')

# Test 6251
# --- translated method: test6251 ---
strBuilder0 = StrBuilder()
int0 = StrBuilder.CAPACITY
string0 = "K"
strTokenizer0 = StrTokenizer.getTSVInstance("K")
strBuilder1 = StrBuilder("K")
strBuilder2 = StrBuilder(57)
strBuilder3 = strBuilder2.appendFixedWidthPadRight(27, (-649), '2')
strBuilder4 = strBuilder0.appendFixedWidthPadRight(57, 27, '2')
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = Object()
strBuilder5 = strBuilder0.appendFixedWidthPadRight(JObject("K", JClass("java.lang.Object")), 81, '2')

# Test 6138
# --- translated method: test6138 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strMatcher0 = StrMatcher.charSetMatcher("")
strBuilder1 = StrBuilder("")
int0 = 4
strBuilder2 = strBuilder0.appendFixedWidthPadRight(4, 416, 'e')
strBuilder3 = strBuilder2.appendFixedWidthPadRight(4, 27, '[')
strBuilder_StrBuilderTokenizer1 = strBuilder1.StrBuilderTokenizer()
object0 = Object()
strBuilder4 = strBuilder2.appendFixedWidthPadRight(JObject(strBuilder1, JClass("java.lang.Object")), 2699, '2')

# Test 5874
# --- translated method: test5874 ---
strBuilder0 = StrBuilder()
int0 = strBuilder0.hashCode()
strTokenizer0 = StrTokenizer.getTSVInstance()
strBuilder1 = StrBuilder(57)
string0 = strBuilder1.leftString(504)
strMatcher0 = StrMatcher.charSetMatcher("")
strBuilder2 = StrBuilder("")
int1 = 27
strBuilder3 = strBuilder2.appendFixedWidthPadRight(57, 27, '2')
strBuilder4 = strBuilder3.appendFixedWidthPadRight(1854, 2449, '2')
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
object0 = Object()
strBuilder5 = strBuilder0.appendFixedWidthPadRight(object0, 57, ',')

# Test 6935
# --- translated method: test6935 ---
strBuilder0 = StrBuilder()
int0 = strBuilder0.hashCode()
strTokenizer0 = StrTokenizer.getTSVInstance("^[>Vb,r@H")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(3, 3, '=')

# Test 6758
# --- translated method: test6758 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = strBuilder0.append(object0)
strBuilder2 = strBuilder0.setLength(2)
strBuilder3 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder2, JClass("java.lang.Object")), 2, '.')

# Test 4771
# --- translated method: test4771 ---
strBuilder0 = StrBuilder()
strTokenizer0 = StrTokenizer.getTSVInstance()
object0 = Object()
strMatcher0 = StrMatcher.charSetMatcher(" WNZ63")
strBuilder1 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder2 = strBuilder1.appendFixedWidthPadRight(76, 5, '-')
strBuilder3 = strBuilder2.appendFixedWidthPadRight(76, 5, '-')
string0 = strBuilder3.substring(4)
strBuilder4 = strBuilder0.deleteAll(strMatcher0)
strBuilder5 = strBuilder0.deleteFirst('-')
string1 = strBuilder0.leftString((-171))
strBuilder6 = strBuilder4.deleteFirst("org.apache.commons.lang.text.StrBuilder")
strBuilder7 = strBuilder1.appendFixedWidthPadRight(78, (-3520), '-')

# Test 7544
# --- translated method: test7544 ---
strBuilder0 = StrBuilder("org.apache.commonslang.text.StrBuilder$StrBuilderWriter")
strBuilder1 = StrBuilder()
strMatcher0 = StrMatcher.splitMatcher()
string0 = "FvnpBx+{"
stringBuffer0 = StringBuffer("FvnpBx+{")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(strBuilder0, JClass("java.lang.Object"))
objectArray0[1] = JObject(strBuilder_StrBuilderTokenizer0, JClass("java.lang.Object"))
strBuilder_StrBuilderTokenizer1 = strBuilder1.StrBuilderTokenizer()
charArray0 = strBuilder0.toCharArray()
strTokenizer0 = StrTokenizer.getCSVInstance()
strBuilder2 = strBuilder1.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "gkc'}.D,6")
int0 = strBuilder1.capacity()
char0 = 'x'
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder0.appendFixedWidthPadRight_original(strBuilder_StrBuilderTokenizer1, 32, 'x')
} catch(Throwable t) {
verifyOracleException(t)

# Test 5579
# --- translated method: test5579 ---
strBuilder0 = StrBuilder("', has a length less than 2")
stringBuffer0 = StringBuffer()
strBuilder1 = StrBuilder("', has a length less than 2")
strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 44, '5')
strBuilder3 = strBuilder2.clear()
strBuilder4 = strBuilder0.appendWithSeparators((Object[]) None, "")
char0 = ','
strBuilder5 = strBuilder4.appendFixedWidthPadRight(1, 1, ',')
stringBuffer1 = StringBuffer("java.class.path")
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder0.replaceAll("length must be valid", "`j#',|SC,!i4")
strMatcher_CharMatcher0 = CharMatcher('O')
strBuilder8 = StrBuilder()
char1 = '/'
int0 = (-1109)
strBuilder9 = strBuilder3.appendFixedWidthPadRight((-1109), 2024, '/')

# Test 5519
# --- translated method: test5519 ---
strBuilder0 = StrBuilder("', has a length less than 2")
stringBuffer0 = StringBuffer()
strBuilder1 = StrBuilder("', has a length less than 2")
strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 44, '5')
strBuilder3 = strBuilder2.clear()
strBuilder4 = strBuilder0.appendWithSeparators((Object[]) None, "")
strBuilder5 = strBuilder4.appendFixedWidthPadRight(1, 1, ',')
stringBuffer1 = StringBuffer("java.class.path")
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder0.replaceAll("length must be valid", "`j#',|SC,!i4")
strMatcher_CharMatcher0 = CharMatcher('O')
strBuilder8 = strBuilder4.deleteFirst(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder9 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder4.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.next()
strBuilder10 = strBuilder8.appendFixedWidthPadRight((-1109), 2024, '/')

# Test 4320
# --- translated method: test4320 ---
strBuilder0 = StrBuilder("', has a length less than 2")
stringBuffer0 = StringBuffer()
strBuilder1 = StrBuilder("', has a length less than 2")
strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 44, '5')
strBuilder3 = strBuilder2.clear()
strBuilder4 = strBuilder0.appendWithSeparators((Object[]) None, "")
strBuilder5 = strBuilder4.appendFixedWidthPadRight(1, 1, ',')
stringBuffer1 = StringBuffer("java.class.path")
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder0.replaceAll("length must be valid", "`j#',|SC,!i4")
strMatcher_CharMatcher0 = CharMatcher('O')
strBuilder8 = strBuilder4.deleteFirst(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder9 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder4.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.next()
strBuilder10 = strBuilder8.appendFixedWidthPadRight((-1109), 2024, '/')

# Test 556
# --- translated method: test556 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-1852), (-1852), 'D')

# Test 187
# --- translated method: test187 ---
strBuilder0 = StrBuilder("")
charArray0 = strBuilder0.toCharArray()
strMatcher_NoMatcher0 = NoMatcher()
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder1 = strBuilder0.deleteAll(JObject(strMatcher_NoMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder0.StrBuilderTokenizer()
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(strBuilder_StrBuilderTokenizer0, JClass("java.lang.Object"))
objectArray0[1] = JObject(strMatcher0, JClass("java.lang.Object"))
objectArray0[2] = JObject("", JClass("java.lang.Object"))
objectArray0[3] = JObject(strMatcher_NoMatcher0, JClass("java.lang.Object"))
objectArray0[4] = JObject(strMatcher_NoMatcher0, JClass("java.lang.Object"))
strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, "os.arch")
strBuilder3 = StrBuilder()
int0 = 131
strBuilder4 = strBuilder0.appendFixedWidthPadRight(131, 131, ' ')

# Test 20124
# --- translated method: test20124 ---
strBuilder0 = StrBuilder("', has a length less than 2")
strBuilder1 = StrBuilder("', has a length less than 2")
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder2.appendNewLine()
strMatcher0 = StrMatcher.spaceMatcher()
int0 = 12
char0 = '!'
strBuilder4 = strBuilder1.appendFixedWidthPadRight(12, 12, '!')

# Test 1331
# --- translated method: test1331 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-1852), (-1852), 'D')
