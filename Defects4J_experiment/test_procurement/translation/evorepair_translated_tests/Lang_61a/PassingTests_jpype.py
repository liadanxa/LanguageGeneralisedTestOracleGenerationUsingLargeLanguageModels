# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_61a\PassingTests.java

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
from java.util import LinkedList
from java.util import List
from java.util import ListIterator
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from java.util.function import Consumer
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

# Test 4489
# --- translated method: test4489 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
strBuilder1 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
int0 = strBuilder1.indexOf("java.endorsed.dirs", 4)
strBuilder2 = StrBuilder("UMix.dvCyUF}h~J]M3")
strBuilder3 = strBuilder1.deleteFirst("java.endorsed.dirs")
strBuilder4 = StrBuilder(2662)
strBuilder5 = StrBuilder(58)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder1.append("java.endorsed.dirs", 2662, 1576)

# Test 4705
# --- translated method: test4705 ---
strBuilder0 = StrBuilder("iE/)'sE1XUSC>2[x/d")
strBuilder1 = strBuilder0.deleteAll("iE/)'sE1XUSC>2[x/d")
strBuilder2 = strBuilder0.append(0.0)
writer0 = strBuilder2.asWriter()
strBuilder3 = strBuilder1.append((-11))
strBuilder4 = strBuilder3.appendFixedWidthPadLeft(JObject(strBuilder0, JClass("java.lang.Object")), (-11), '%')
boolean0 = strBuilder1.isEmpty()
strBuilder5 = strBuilder2.replaceFirst('=', 'p')
strBuilder6 = strBuilder1.deleteAll_original("MYg_E;QSE")
linkedList0 = LinkedList()
strBuilder7 = strBuilder6.appendWithSeparators(JObject(linkedList0, JClass("java.util.Collection")), "iE/)'sE1XUSC>2[x/d")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write((-1251))
strMatcher0 = StrMatcher.commaMatcher()
strBuilder_StrBuilderTokenizer0 = strBuilder6.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setIgnoredMatcher(strMatcher0)
strBuilder8 = strBuilder0.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "iE/)'sE1XUSC>2[x/d")
strBuilder9 = strBuilder0.replaceAll(strMatcher0, "")
strBuilder10 = StrBuilder("")
strBuilder11 = strBuilder10.replaceAll("o", "l8 <5w2M~V*OiR#dG")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1530
strBuilder7.substring((-1530))
} catch(Throwable t) {
verifyOracleException(t)

# Test 5200
# --- translated method: test5200 ---
strBuilder0 = StrBuilder("iE/)'sE1XUSC>2[x/d")
strBuilder1 = strBuilder0.deleteAll("iE/)'sE1XUSC>2[x/d")
strBuilder2 = strBuilder0.append(0.0)
strBuilder3 = strBuilder2.append((JLong(-1619)))
writer0 = strBuilder2.asWriter()
strBuilder4 = strBuilder0.append((-1.0))
writer1 = strBuilder0.asWriter()
strBuilder5 = strBuilder1.deleteFirst("iE/)'sE1XUSC>2[x/d")
strBuilder6 = strBuilder5.trim()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder6.replace(31, 31, "iE/)'sE1XUSC>2[x/d")
} catch(Throwable t) {
verifyOracleException(t)

# Test 238
# --- translated method: test238 ---
string0 = "iE/)'sE1XUSC>2[x/d"
strBuilder0 = StrBuilder("iE/)'sE1XUSC>2[x/d")
strBuilder1 = strBuilder0.deleteAll("iE/)'sE1XUSC>2[x/d")
int0 = 5
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 5
strBuilder1.insert(5, '5')
} catch(Throwable t) {
verifyOracleException(t)

# Test 70
# --- translated method: test70 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
int0 = 0
strBuilder0.validateIndex(0)
strBuilder1 = strBuilder0.deleteAll("iE/)'sE1XUSC>2[x/d")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 5
strBuilder1.insert(5, '?')
} catch(Throwable t) {
verifyOracleException(t)

# Test 9192
# --- translated method: test9192 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst(JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder1.append(JObject(None, JClass("java.lang.String")))
strBuilder3 = strBuilder0.deleteAll("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder4 = strBuilder2.deleteFirst("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -214
strBuilder0.insert((-214), JLong(291))
} catch(Throwable t) {
verifyOracleException(t)

# Test 9828
# --- translated method: test9828 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder((-4910))
strBuilder2 = strBuilder1.appendNewLine()
strBuilder3 = strBuilder2.replaceAll("length must be valid", "")
strBuilder4 = strBuilder1.appendFixedWidthPadRight(10, 10, 'C')
strBuilder5 = strBuilder2.ensureCapacity((-4532))
string0 = strBuilder0.leftString((-3519))
strBuilder6 = strBuilder5.append(1)
int0 = strBuilder5.indexOf("", (-4532))
strBuilder7 = StrBuilder()
strBuilder8 = strBuilder7.deleteAll("@&[8sD#oC`V")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 39
strBuilder0.insert(39, True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 9401
# --- translated method: test9401 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst(JObject(None, JClass("java.lang.String")))
object0 = Object()
object1 = Object()
int0 = strBuilder1.indexOf("", (-472))
strBuilder2 = strBuilder1.deleteAll(JObject(None, JClass("java.lang.String")))
charArray0 = new char[4]
charArray0[0] = 'd'
charArray0[1] = '8'
charArray0[2] = 'w'
charArray0[3] = '~'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.replace(strMatcher0, "G!pV\"wC|Ao\"wc}-B>;N", 1, (-472), (-1))

# Test 22
# --- translated method: test22 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder2 = strBuilder0.replaceFirst('%', '7')
strBuilder3 = strBuilder2.append(strBuilder0)
strBuilder4 = strBuilder0.clear()
strBuilder5 = strBuilder4.appendNewLine()
strBuilder6 = strBuilder4.replaceAll(".\"lD^:rj{BnK.", "|*[qIlO'")
strBuilder6.size = 0
int0 = 102
strBuilder7 = strBuilder0.ensureCapacity(102)
strBuilder8 = strBuilder7.append(1602.444666)
strMatcher_NoMatcher0 = NoMatcher()
int1 = strBuilder8.lastIndexOf(JObject(strMatcher_NoMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), 0)
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
string0 = "length must be valid"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -58
strBuilder_StrBuilderWriter0.append(JObject("length must be valid", JClass("CharSequence")), 57, (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 20
# --- translated method: test20 ---
strBuilder0 = StrBuilder()
string0 = None
strBuilder1 = strBuilder0.deleteAll_original(JObject(None, JClass("java.lang.String")))
int0 = (-1749)
charArray0 = new char[6]
charArray0[0] = '8'
char0 = 'T'
charArray0[1] = 'T'
charArray0[2] = 'a'
char1 = '1'
charArray0[3] = '1'
charArray0[4] = '/'
char2 = 'c'
charArray0[5] = 'c'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1749
strBuilder1.getChars((-1749), 116, charArray0, (-1749))
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
strBuilder0 = StrBuilder("Irix")
string0 = strBuilder0.toString()
strMatcher0 = StrMatcher.tabMatcher()
int0 = strBuilder0.indexOf(strMatcher0, 1187)
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder1.replaceFirst(strMatcher0, "Irix")
int1 = 0
strBuilder1.validateIndex(0)
strBuilder3 = strBuilder1.deleteAll("Irix")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.substring(1324)
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
strBuilder0 = StrBuilder("Irix")
string0 = strBuilder0.toString()
strMatcher0 = StrMatcher.tabMatcher()
int0 = strBuilder0.indexOf(strMatcher0, 1187)
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder1.replaceFirst(strMatcher0, "Irix")
int1 = 0
strBuilder1.validateIndex(0)
strBuilder3 = strBuilder1.deleteAll("Irix")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.substring(1324)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6791
# --- translated method: test6791 ---
strBuilder0 = StrBuilder("`FYUqIi3cPu2")
strBuilder1 = strBuilder0.deleteAll("")
strBuilder2 = strBuilder0.deleteFirst("`FYUqIi3cPu2")
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
strBuilder3 = strBuilder1.replaceFirst("", ")=yN%r")
strBuilder_StrBuilderReader0.reset()
strBuilder4 = strBuilder3.appendFixedWidthPadLeft(JObject(strBuilder_StrBuilderWriter0, JClass("java.lang.Object")), 3171, '@')
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder5.append(strBuilder3)
string0 = strBuilder5.rightString((-1943))
charArray0 = strBuilder3.toCharArray()
int0 = strBuilder3.indexOf(")=yN%r")
strBuilder7 = StrBuilder("`FYUqIi3cPu2")
boolean0 = strBuilder6.contains('#')
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1354
strBuilder6.substring((-1354), 1421)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6471
# --- translated method: test6471 ---
strBuilder0 = StrBuilder("`FYUqIi3cPu2")
string0 = "Invalid length: "
strBuilder1 = strBuilder0.deleteAll("Invalid length: ")
strBuilder2 = strBuilder0.deleteFirst("`FYUqIi3cPu2")
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
charArray0 = strBuilder2.toCharArray()
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder1.append(JObject(strBuilder3, JClass("java.lang.Object")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder4.append(strBuilder3, 2, 2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6596
# --- translated method: test6596 ---
strBuilder0 = StrBuilder("#H Y>@Ok;j8GQQ9")
strBuilder1 = strBuilder0.replaceAll("2X`#}o5JuoOFr_np9", "./f:bt|D:")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder2 = StrBuilder(301)
strBuilder3 = strBuilder0.deleteAll("#H Y>@Ok;j8GQQ9")
strBuilder4 = StrBuilder(2)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2508
strBuilder4.deleteCharAt((-2508))

# Test 6416
# --- translated method: test6416 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteAll("1'OQ-ErL6qQq;9")
strBuilder2 = StrBuilder((-339))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 116
strBuilder1.deleteCharAt(116)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2330
# --- translated method: test2330 ---
strBuilder0 = StrBuilder("`FYUqIi3cPu2")
strBuilder1 = strBuilder0.deleteAll_original("1'OQ-ErL6qQq;9")
strBuilder2 = strBuilder1.deleteAll("2g<o b<*^_Y")
stringBuffer0 = StringBuffer(JObject("2g<o b<*^_Y", JClass("CharSequence")))
strBuilder3 = strBuilder0.append(stringBuffer0)
strBuilder4 = StrBuilder(47)
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
strBuilder5 = strBuilder2.replaceAll("`FYUqIi3cPu2", "`FYUqIi3cPu2")
strBuilder_StrBuilderWriter1 = strBuilder3.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.replace(403, 2, "2g<o b<*^_Y")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2183
# --- translated method: test2183 ---
strBuilder0 = StrBuilder("LB;Jj;tV6")
strBuilder1 = strBuilder0.replaceAll("", "./f:bt|D:")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strMatcher0 = StrMatcher.noneMatcher()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
strBuilder2 = strBuilder0.replaceFirst("java.specification.version", JObject(None, JClass("java.lang.String")))
strBuilder3 = StrBuilder("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder3.StrBuilderTokenizer()
strMatcher1 = strBuilder_StrBuilderTokenizer0.getIgnoredMatcher()
strBuilder4 = strBuilder1.deleteFirst("{")
charArray0 = new char[5]
charArray0[0] = 'W'
charArray0[1] = '?'
charArray0[2] = 'i'
charArray0[3] = '-'
charArray0[4] = '['
strMatcher2 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = strBuilder0.deleteAll(strMatcher2)
strBuilder6 = strBuilder3.clear()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -925
strBuilder4.toCharArray((-925), (-2546))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1099
# --- translated method: test1099 ---
strBuilder0 = StrBuilder("`FYUqIi3cPu2")
strBuilder1 = strBuilder0.deleteAll_original("1'OQ-ErL6qQq;9")
strBuilder2 = strBuilder1.deleteAll_original("`FYUqIi3cPu2")
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder2.StrBuilderWriter()
strBuilder_StrBuilderWriter1.write(")``*4.78")
strBuilder_StrBuilderWriter1.write(JObject(None, JClass("java.lang.String")))
int0 = strBuilder0.indexOf('I')
strBuilder3 = strBuilder1.append(1.0)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder0.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getIgnoredMatcher()
strBuilder4 = strBuilder3.deleteFirst("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
charArray0 = new char[2]
charArray0[0] = 'I'
charArray0[1] = 'I'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = strBuilder3.deleteAll(strMatcher1)
strBuilder6 = strBuilder1.clear()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2546
strBuilder0.toCharArray((-2546), (-925))
} catch(Throwable t) {
verifyOracleException(t)

# Test 905
# --- translated method: test905 ---
string0 = "os.arch"
strBuilder0 = StrBuilder("os.arch")
strBuilder1 = strBuilder0.deleteAll("B#F@X%f")
strBuilder2 = strBuilder0.append(JObject(None, JClass("StringBuffer")))
charArray0 = new char[9]
charArray0[0] = 'S'
charArray0[1] = 'F'
charArray0[2] = 'C'
charArray0[3] = ''
charArray0[6] = '>'
charArray0[5] = '0'
charArray0[6] = '&'
charArray0[7] = 'X'
charArray0[8] = 'U'
strBuilder3 = strBuilder1.append(charArray0)
int0 = strBuilder0.lastIndexOf("os.arch", (-320))
strMatcher0 = StrMatcher.trimMatcher()
charArray1 = new char[0]
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
strMatcher0.isMatch(charArray1, (-1), (-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 100
# --- translated method: test100 ---
string0 = "os.arch"
strBuilder0 = StrBuilder("os.arch")
strBuilder1 = strBuilder0.deleteAll("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder2 = strBuilder0.append(JObject(None, JClass("StringBuffer")))
charArray0 = new char[9]
charArray0[0] = 'S'
charArray0[1] = 'F'
charArray0[2] = 'C'
charArray0[3] = ''
charArray0[4] = '>'
charArray0[5] = '0'
charArray0[6] = '&'
charArray0[7] = 'X'
charArray0[8] = 'U'
strBuilder3 = strBuilder1.append(charArray0)
int0 = strBuilder0.lastIndexOf("os.arch", (-320))
strMatcher0 = StrMatcher.trimMatcher()
charArray1 = new char[0]
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
strMatcher0.isMatch(charArray1, (-1), (-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 78
# --- translated method: test78 ---
strBuilder0 = StrBuilder(305)
strBuilder1 = strBuilder0.appendNull()
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder2 = strBuilder0.deleteAll("")
string0 = strBuilder0.getNewLineText()
strBuilder3 = strBuilder2.deleteAll('4')
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string1 = ""
strBuilder4 = strBuilder2.replaceAll("_}AY)]FJfL}5", "")
strBuilder5 = strBuilder2.appendWithSeparators(JObject(strBuilder_StrBuilderTokenizer0, JClass("java.util.Iterator")), JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("", 305, (-812))

# Test 1099
# --- translated method: test1099 ---
strBuilder0 = StrBuilder("`FYUqIi3cPu2")
strBuilder1 = strBuilder0.deleteAll_original("1'OQ-ErL6qQq;9")
strBuilder2 = strBuilder1.deleteAll_original("`FYUqIi3cPu2")
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder2.StrBuilderWriter()
strBuilder_StrBuilderWriter1.write(")``*4.78")
strBuilder_StrBuilderWriter1.write(JObject(None, JClass("java.lang.String")))
int0 = strBuilder0.indexOf('I')
strBuilder3 = strBuilder1.append(1.0)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder0.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getIgnoredMatcher()
strBuilder4 = strBuilder3.deleteFirst("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
charArray0 = new char[2]
charArray0[0] = 'I'
charArray0[1] = 'I'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = strBuilder3.deleteAll(strMatcher1)
strBuilder6 = strBuilder1.clear()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2546
strBuilder0.toCharArray((-2546), (-925))
} catch(Throwable t) {
verifyOracleException(t)

# Test 905
# --- translated method: test905 ---
string0 = "os.arch"
strBuilder0 = StrBuilder("os.arch")
strBuilder1 = strBuilder0.deleteAll("B#F@X%f")
strBuilder2 = strBuilder0.append(JObject(None, JClass("StringBuffer")))
charArray0 = new char[9]
charArray0[0] = 'S'
charArray0[1] = 'F'
charArray0[2] = 'C'
charArray0[3] = ''
charArray0[6] = '>'
charArray0[5] = '0'
charArray0[6] = '&'
charArray0[7] = 'X'
charArray0[8] = 'U'
strBuilder3 = strBuilder1.append(charArray0)
int0 = strBuilder0.lastIndexOf("os.arch", (-320))
strMatcher0 = StrMatcher.trimMatcher()
charArray1 = new char[0]
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
strMatcher0.isMatch(charArray1, (-1), (-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 100
# --- translated method: test100 ---
string0 = "os.arch"
strBuilder0 = StrBuilder("os.arch")
strBuilder1 = strBuilder0.deleteAll("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder2 = strBuilder0.append(JObject(None, JClass("StringBuffer")))
charArray0 = new char[9]
charArray0[0] = 'S'
charArray0[1] = 'F'
charArray0[2] = 'C'
charArray0[3] = ''
charArray0[4] = '>'
charArray0[5] = '0'
charArray0[6] = '&'
charArray0[7] = 'X'
charArray0[8] = 'U'
strBuilder3 = strBuilder1.append(charArray0)
int0 = strBuilder0.lastIndexOf("os.arch", (-320))
strMatcher0 = StrMatcher.trimMatcher()
charArray1 = new char[0]
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# -1
strMatcher0.isMatch(charArray1, (-1), (-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 8132
# --- translated method: test8132 ---
strBuilder0 = new StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
strBuilder1 = new StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
strBuilder2 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
strMatcher0 = StrMatcher.noneMatcher()
strMatcher1 = StrMatcher.charSetMatcher("<Zn&w~T@h^0wOZ+&R(=")
strBuilder3 = StrBuilder("KV<")
strBuilder4 = strBuilder2.deleteFirst("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
boolean0 = strBuilder_StrBuilderReader0.ready()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder4.replace(710, 3860, JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6528
# --- translated method: test6528 ---
strBuilder0 = new StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder0.appendNewLine()
strBuilder3 = strBuilder2.append(strBuilder0)
strBuilder4 = strBuilder1.replaceFirst("b", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
stringBuffer0 = StringBuffer("length must be valid")
stringBuffer1 = StringBuffer("")
strBuilder5 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
boolean0 = strBuilder4.startsWith("<Zn&w~T@h^0wOZ+&R(=")
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder6 = StrBuilder("")
strBuilder7 = StrBuilder()
strBuilder8 = strBuilder7.deleteFirst("b")
strBuilder_StrBuilderReader0 = strBuilder2.StrBuilderReader()
boolean1 = strBuilder_StrBuilderReader0.ready()
strMatcher_CharMatcher0 = CharMatcher('6')
strBuilder9 = strBuilder0.replaceFirst(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "b")
strBuilder10 = strBuilder7.replaceAll('6', '6')
charArray0 = new char[4]
charArray0[0] = '6'
charArray0[1] = '6'
charArray0[2] = '6'
charArray0[3] = '6'
# Undeclared exception: java.lang.IndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder_StrBuilderReader0.read(charArray0, 101, 101)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3285
# --- translated method: test3285 ---
strBuilder0 = new StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder0.appendNewLine()
strBuilder3 = strBuilder2.append(strBuilder0)
strBuilder4 = strBuilder1.replaceFirst("b", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
stringBuffer0 = StringBuffer("length must be valid")
stringBuffer1 = StringBuffer("")
strBuilder5 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder6 = strBuilder5.deleteFirst("")
boolean0 = strBuilder4.startsWith("<Zn&w~T@h^0wOZ+&R(=")
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder7 = strBuilder5.insert(1, "fTu8^aMrD`t9m}")
strBuilder8 = StrBuilder(101)
strBuilder9 = strBuilder8.minimizeCapacity()
stringBuffer2 = StringBuffer()
strBuilder10 = StrBuilder()
strBuilder11 = strBuilder1.append(stringBuffer2)
strBuilder12 = strBuilder5.deleteFirst("<Zn&w~T@h^0wOZ+&R(=")
strBuilder_StrBuilderReader0 = strBuilder11.StrBuilderReader()
boolean1 = strBuilder_StrBuilderReader0.ready()
charArray0 = new char[6]
charArray0[0] = '\"'
charArray0[1] = 'S'
charArray0[2] = 'f'
charArray0[3] = '1'
charArray0[4] = '+'
charArray0[5] = 'w'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: 101
strBuilder12.append(charArray0, 101, 101)

# Test 2358
# --- translated method: test2358 ---
strBuilder0 = new StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder0.appendNewLine()
strBuilder3 = strBuilder2.append(strBuilder0)
strBuilder4 = strBuilder1.replaceFirst("b", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
stringBuffer0 = StringBuffer("length must be valid")
stringBuffer1 = StringBuffer("")
strBuilder5 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
boolean0 = strBuilder4.startsWith("<Zn&w~T@h^0wOZ+&R(=")
strTokenizer0 = strBuilder1.asTokenizer()
charArray0 = new char[3]
charArray0[0] = '|'
charArray0[1] = '_'
charArray0[2] = '$'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: 1387
strBuilder0.append(charArray0, 1387, 1387)
} catch(Throwable t) {
verifyOracleException(t)

# Test 11234
# --- translated method: test11234 ---
strBuilder0 = StrBuilder("user.language")
strBuilder1 = strBuilder0.append(5)
strBuilder2 = strBuilder1.replaceAll("user.language", ":N ;.|E/#v2")
strBuilder3 = strBuilder2.deleteAll("")
strBuilder4 = StrBuilder()
strBuilder5 = StrBuilder("FKl,Wd$e;,di")
strBuilder6 = StrBuilder(5)
strBuilder7 = strBuilder2.append('\"')
boolean0 = strBuilder7.contains("")
strBuilder8 = StrBuilder(JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1804
strBuilder1.insert((-1804), ",?&NNOiMnUZkc1jw")
} catch(Throwable t) {
verifyOracleException(t)

# Test 996
# --- translated method: test996 ---
strBuilder0 = StrBuilder(661)
linkedList0 = LinkedList()
strBuilder1 = strBuilder0.appendWithSeparators(JObject(linkedList0, JClass("java.util.Collection")), "")
strMatcher0 = StrMatcher.doubleQuoteMatcher()
charArray0 = new char[5]
charArray0[0] = 'q'
charArray0[1] = '&'
charArray0[2] = '_'
charArray0[3] = '&'
charArray0[4] = '_'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
boolean0 = strBuilder1.contains(strMatcher1)
strBuilder2 = strBuilder0.setNewLineText("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder3 = strBuilder1.append(1118)
strBuilder4 = strBuilder3.appendFixedWidthPadRight(97, 97, '_')
strBuilder5 = strBuilder3.deleteAll("kCV=yCR~H[[14N@")
strBuilder6 = strBuilder5.setLength(11)
string0 = strBuilder3.rightString(661)
strBuilder7 = strBuilder2.append(11)
stringBuffer0 = None
stringBuffer0 = StringBuffer((-2419))
} catch(Throwable t) {
verifyOracleException(t)

# Test 10255
# --- translated method: test10255 ---
strBuilder0 = StrBuilder("wv.ghb3")
strBuilder1 = strBuilder0.append(JFloat(0.0))
strBuilder2 = strBuilder0.append(JFloat(0.0))
strBuilder3 = strBuilder0.deleteFirst("wv.ghb3")
strBuilder4 = strBuilder3.deleteAll("startIndex must be valid")
strBuilder_StrBuilderReader0 = strBuilder3.StrBuilderReader()
int0 = strBuilder_StrBuilderReader0.read()
strBuilder5 = strBuilder4.setNewLineText("")
strBuilder6 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 48
strBuilder6.insert(48, JDouble(JFloat(0.0)))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6183
# --- translated method: test6183 ---
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("awt.toolkit")
strBuilder2 = strBuilder0.deleteFirst('L')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder2.insert(0, "awt.toolkit")
strBuilder4 = strBuilder2.append(0.0)
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder5 = strBuilder0.replaceAll("awt.toolkit", "awt.toolkit")
strBuilder6 = StrBuilder("awt.toolkit")
charArray0 = strBuilder6.toCharArray()
strBuilder7 = strBuilder0.deleteAll(">JO.&sv|=")
strBuilder8 = strBuilder0.append('L')
strBuilder9 = strBuilder6.insert(0, False)
strBuilder10 = strBuilder3.appendNewLine()
strBuilder11 = strBuilder10.reverse()
string0 = strBuilder11.rightString(0)
strBuilder12 = strBuilder6.deleteFirst("awt.toolkit")
strBuilder13 = strBuilder12.deleteAll("awt.toolkit")
strBuilder14 = strBuilder10.replaceAll('y', 'y')
strBuilder15 = strBuilder0.replaceAll('L', ',')
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2108
strBuilder10.insert((-2108), 'L')
} catch(Throwable t) {
verifyOracleException(t)

# Test 5191
# --- translated method: test5191 ---
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("awt.toolkit")
strBuilder2 = strBuilder0.deleteFirst('L')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder2.insert(0, "awt.toolkit")
strBuilder4 = strBuilder2.append(0.0)
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit")
strBuilder6 = StrBuilder("Invalid offset: ")
charArray0 = strBuilder6.toCharArray()
strBuilder7 = strBuilder0.append('L')
strBuilder8 = strBuilder6.insert(0, False)
strBuilder9 = strBuilder3.appendNewLine()
strBuilder10 = strBuilder9.reverse()
string0 = strBuilder10.rightString(0)
strBuilder11 = strBuilder6.deleteFirst("Invalid offset: ")
strBuilder12 = strBuilder11.deleteAll("awt.toolkit")
strBuilder13 = strBuilder9.replaceAll('y', 'y')
strBuilder14 = strBuilder0.replaceAll('L', ',')
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2108
strBuilder9.insert((-2108), 'L')
} catch(Throwable t) {
verifyOracleException(t)

# Test 3658
# --- translated method: test3658 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(1769, 1769, '5')
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
int0 = strBuilder0.indexOf("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
charArray0 = strBuilder0.toCharArray()
strBuilder2 = strBuilder0.append('5')
strBuilder3 = strBuilder2.appendNewLine()
strBuilder4 = strBuilder2.reverse()
strBuilder5 = strBuilder4.deleteFirst("x")
strBuilder6 = strBuilder2.deleteAll("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter")
strBuilder_StrBuilderReader0 = strBuilder6.StrBuilderReader()
int1 = strBuilder_StrBuilderReader0.read()
strBuilder7 = strBuilder6.replaceAll('M', 'M')
strBuilder8 = strBuilder4.replaceAll('L', 'M')
charArray1 = new char[4]
charArray1[0] = '8'
charArray1[1] = '5'
charArray1[2] = '5'
charArray1[3] = '8'
# Undeclared exception: java.lang.IndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder_StrBuilderReader0.read(charArray1, 519, 479)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3144
# --- translated method: test3144 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder0.append(JObject(None, JClass("StringBuffer")), 22, 22)
strBuilder3 = strBuilder0.appendFixedWidthPadRight(7, 116, '\'')
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
int0 = strBuilder3.indexOf("")
strBuilder4 = StrBuilder("remove() is unsupported")
strMatcher0 = strBuilder_StrBuilderTokenizer0.getQuoteMatcher()
strMatcher1 = StrMatcher.stringMatcher(JObject(None, JClass("java.lang.String")))
int1 = strBuilder4.lastIndexOf(strMatcher1)
strBuilder5 = StrBuilder(0)
int2 = strBuilder5.indexOf(JObject(None, JClass("java.lang.String")), 7)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.insert((-1), JFloat(0.0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 7413
# --- translated method: test7413 ---
strBuilder0 = StrBuilder("4.0")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = StrBuilder("4.0")
strBuilder2 = strBuilder0.replaceAll("-Q>XoCSY3'H$7HNww#'", "org.apache.commons.lang.text.StrBuilder")
strBuilder3 = strBuilder1.trim()
strBuilder4 = strBuilder3.appendFixedWidthPadRight(0, (-815), 'x')
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charArray0 = new char[3]
charArray0[1] = 'W'
charArray0[2] = 'u'
charArray1 = strBuilder2.toCharArray(0, 0)
strBuilder5 = strBuilder2.insert(0, charArray0)
strBuilder6 = strBuilder2.deleteFirst("lI'9")
strBuilder7 = strBuilder0.deleteAll("user.dir")
strBuilder8 = StrBuilder("^Qq?")
strBuilder9 = StrBuilder(117)
object1 = strBuilder_StrBuilderTokenizer0.next()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 117
strBuilder1.insert(117, JObject("\u0000Wu4.0", JClass("java.lang.Object")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 7299
# --- translated method: test7299 ---
strBuilder0 = StrBuilder("4.0")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = StrBuilder("4.0")
strBuilder2 = strBuilder1.deleteAll_original("lI'9")
strBuilder3 = StrBuilder(0)
string0 = "-Q>XoCSY3'H$7HNww#'"
strBuilder4 = strBuilder3.replaceAll("-Q>XoCSY3'H$7HNww#'", "org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder3.trim()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charArray0 = new char[3]
charArray0[0] = 'R'
charArray0[1] = 'W'
charArray0[2] = 'u'
strBuilder6 = strBuilder4.insert(0, charArray0)
strBuilder7 = strBuilder4.deleteFirst("lI'9")
strBuilder8 = strBuilder0.deleteAll("user.dir")
strBuilder9 = StrBuilder("^Qq?")
strBuilder10 = StrBuilder(117)
object1 = strBuilder_StrBuilderTokenizer0.next()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 117
strBuilder1.insert(117, JObject("4.0", JClass("java.lang.Object")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 7279
# --- translated method: test7279 ---
strBuilder0 = StrBuilder("SeO<;gZ{A8aw28\"xw")
int0 = strBuilder0.indexOf("SeO<;gZ{A8aw28\"xw")
string0 = None
int1 = strBuilder0.indexOf(JObject(None, JClass("java.lang.String")))
strBuilder1 = strBuilder0.deleteAll_original(JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = StrBuilder((-1))
strBuilder4 = StrBuilder(" 7\"982T?")
strBuilder5 = strBuilder4.append(JDouble((-1)))
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
charArray0 = new char[6]
charArray0[0] = 'w'
charArray0[1] = 'K'
strBuilder6 = StrBuilder(JObject(None, JClass("java.lang.String")))
strBuilder7 = strBuilder6.deleteFirst("3J`&/r}PY")
strBuilder8 = strBuilder1.deleteAll("user.dir")
strBuilder9 = StrBuilder("8}*!^<J")
strBuilder10 = StrBuilder(0)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.next()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2238
strBuilder7.insert((-2238), JObject("3J`&/r}PY", JClass("java.lang.Object")))

# Test 6732
# --- translated method: test6732 ---
strBuilder0 = StrBuilder("4.0")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = StrBuilder("4.0")
strBuilder2 = strBuilder1.deleteAll_original("lI'9")
strBuilder3 = StrBuilder(0)
strBuilder4 = strBuilder3.replaceAll("-Q>XoCSY3'H$7HNww#'", "org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder3.trim()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charArray0 = new char[3]
charArray0[0] = 'R'
charArray0[1] = 'W'
charArray0[2] = 'u'
strBuilder6 = strBuilder4.insert(0, charArray0)
strBuilder7 = strBuilder4.deleteFirst("lI'9")
strBuilder8 = strBuilder0.deleteAll("user.dir")
strBuilder9 = StrBuilder("^Qq?")
strBuilder10 = StrBuilder(117)
object1 = strBuilder_StrBuilderTokenizer0.next()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 117
strBuilder1.insert(117, JObject("4.0", JClass("java.lang.Object")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3521
# --- translated method: test3521 ---
strBuilder0 = StrBuilder("user.timezone")
strBuilder1 = strBuilder0.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder2 = strBuilder1.insert(0, "/nd)Ppf.%0W^'X~u")
strBuilder3 = strBuilder2.deleteAll("")
strBuilder4 = strBuilder0.appendFixedWidthPadLeft(JObject("user.timezone", JClass("java.lang.Object")), 2021, 'Y')
strTokenizer0 = strBuilder0.asTokenizer()
int0 = strBuilder1.indexOf("0I[aA:PT")
strBuilder5 = StrBuilder((-290))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder6 = strBuilder3.replaceAll("", ", Length: 0")
boolean0 = strBuilder1.startsWith(", Length: 0")
strBuilder7 = StrBuilder((-290))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 57
strBuilder7.insert(57, "")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1319
# --- translated method: test1319 ---
strBuilder0 = StrBuilder("java.specification.name")
strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name")
strBuilder2 = StrBuilder('`')
strMatcher_TrimMatcher0 = TrimMatcher()
strMatcher_StringMatcher0 = StringMatcher("java.specification.name")
boolean0 = strBuilder2.contains(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder3 = strBuilder2.deleteAll("java.specification.name")
strBuilder4 = StrBuilder(0)
strBuilder5 = StrBuilder("")
reader0 = strBuilder5.asReader()
strBuilder6 = strBuilder2.insert(0, (-2926.5412381209))
strBuilder7 = StrBuilder()
strBuilder8 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder4.append(strBuilder8, (-463), 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6966
# --- translated method: test6966 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader1 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
char0 = '('
int1 = strBuilder_StrBuilderReader1.read()
strBuilder3 = strBuilder1.deleteAll_original("length must be valid")
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 32
strBuilder4.insert(32, JFloat(32))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6739
# --- translated method: test6739 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
charArray0 = new char[6]
charArray0[0] = '('
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray0[5] = '('
string0 = strBuilder2.substring(32)
strBuilder3 = StrBuilder("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder0.replaceAll("", "okeizer")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1676
strBuilder1.insert((-1676), charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6563
# --- translated method: test6563 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
charArray0 = new char[6]
charArray0[0] = '('
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
strBuilder3 = StrBuilder((-977))
strBuilder4 = strBuilder0.append(43)
strBuilder5 = strBuilder3.deleteAll("")
int1 = strBuilder1.lastIndexOf('(')
strBuilder6 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrTokenizer", "w~=s;uW")
strBuilder7 = StrBuilder((-1))
strBuilder8 = strBuilder5.replaceAll("dJy~(N~sV\u0002 P,u'I>", "[Defects4J_BugReport_Violation]")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("", (-501), 110)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6012
# --- translated method: test6012 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder(114)
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder3.replaceAll("", "")
strBuilder7 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1146
strBuilder7.insert(1146, 383)
} catch(Throwable t) {
verifyOracleException(t)

# Test 914
# --- translated method: test914 ---
strBuilder0 = StrBuilder((-1990))
char0 = 'A'
char1 = 'y'
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder2 = strBuilder1.replaceAll("", "length must be valid")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.delete(3, 1122)
} catch(Throwable t) {
verifyOracleException(t)

# Test 338
# --- translated method: test338 ---
strBuilder0 = StrBuilder()
strMatcher0 = StrMatcher.spaceMatcher()
boolean0 = strBuilder0.contains(strMatcher0)
strMatcher1 = StrMatcher.charSetMatcher("")
strBuilder1 = strBuilder0.deleteAll('K')
strBuilder2 = strBuilder1.deleteFirst(strMatcher0)
strBuilder3 = strBuilder0.append(0)
strBuilder4 = strBuilder3.append(strBuilder0, 0, 0)
strBuilder5 = strBuilder0.deleteAll("line.separator")
int0 = strBuilder3.lastIndexOf('K')
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 3997
strBuilder0.deleteCharAt(3997)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2559
# --- translated method: test2559 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = strBuilder0.deleteAll("user.region")
strBuilder4 = strBuilder1.deleteAll_original("1.1")
strBuilder5 = strBuilder3.replaceAll("", "")
strBuilder6 = StrBuilder(32)
strBuilder7 = strBuilder3.append(JLong(32))
strBuilder8 = StrBuilder()
strBuilder9 = StrBuilder(18)
strBuilder_StrBuilderWriter0 = strBuilder9.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -560
strBuilder7.insert((-560), JFloat(32))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2261
# --- translated method: test2261 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = strBuilder0.deleteAll("user.region")
strBuilder4 = strBuilder1.deleteAll_original("1.1")
strBuilder5 = strBuilder3.deleteAll_original("user.region")
strBuilder6 = strBuilder2.replaceAll("oAE:]e]eD2h,V?Tx", "JN\"B'n<H@/R%V{p")
strBuilder7 = StrBuilder(32)
strBuilder8 = strBuilder7.append(JLong(32))
strBuilder9 = StrBuilder()
strBuilder10 = strBuilder9.replaceAll("En_K#l]+7Am+l|Tk", "")
strBuilder_StrBuilderWriter0 = strBuilder10.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder8.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("JN\"B'n<H@/R%V{p", 32, 34)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2235
# --- translated method: test2235 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = strBuilder0.deleteAll("user.region")
strBuilder4 = strBuilder3.deleteAll_original("1.1")
strBuilder5 = strBuilder4.deleteAll("user.region")
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder4.deleteAll("c{`&*)|FI;")
strBuilder8 = strBuilder5.replaceAll("c{`&*)|FI;", "")
strBuilder9 = StrBuilder(57)
strBuilder10 = StrBuilder(57)
strBuilder11 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrMatcher$CharMatcher", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder_StrBuilderWriter0 = strBuilder10.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("org.apache.commons.lang.text.StrMatcher$CharMatcher", (-4133), 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1934
# --- translated method: test1934 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = StrBuilder(2458)
strBuilder4 = strBuilder1.append((-2364))
strBuilder5 = strBuilder2.deleteAll("', has a length less than 2")
strBuilder6 = strBuilder5.deleteAll_original("1.1")
strBuilder7 = strBuilder3.replaceAll("', has a length less than 2", "")
strBuilder8 = StrBuilder(32)
strBuilder9 = StrBuilder()
strBuilder10 = strBuilder9.append((JLong(-2576)))
strBuilder11 = strBuilder6.replaceAll("user.region", "")
strBuilder_StrBuilderWriter0 = strBuilder7.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder2.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("org.apache.commons.lang.text.StrBuilder", (-165), (-165))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1883
# --- translated method: test1883 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader0.read()
strBuilder3 = strBuilder1.deleteAll("s[5")
strBuilder4 = strBuilder3.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder5 = strBuilder0.deleteAll_original("s[5")
strBuilder6 = strBuilder4.replaceAll("1.1", "user.region")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder7 = StrBuilder("length must be valid")
strBuilder_StrBuilderWriter1 = strBuilder7.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1339
# --- translated method: test1339 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
string0 = strBuilder0.midString((-1210), 39)
int0 = StrBuilder.CAPACITY
strBuilder2 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder()
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder3.replaceAll("", "")
strBuilder7 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 102
strBuilder8.insert(102, charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2163
# --- translated method: test2163 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
string0 = strBuilder0.midString((-1210), 39)
int0 = StrBuilder.CAPACITY
strBuilder2 = StrBuilder("org.apache.commons.lang.text.StrTokeniz")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder()
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder1.append(32)
strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz")
strBuilder8 = StrBuilder("H.0")
int2 = strBuilder8.lastIndexOf('#')
strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur")
strBuilder10 = StrBuilder((-1958))
strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|")
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("J@b", 174, 39)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2491
# --- translated method: test2491 ---
strBuilder0 = StrBuilder("`F")
stringBuffer0 = strBuilder0.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder1 = strBuilder0.deleteAll("`F")
strBuilder2 = StrBuilder(32)
strBuilder3 = strBuilder0.append(32)
strBuilder4 = strBuilder1.deleteAll("`F")
strBuilder5 = strBuilder2.deleteAll_original("1.1")
strBuilder6 = strBuilder1.replaceAll(JObject(None, JClass("java.lang.String")), "`F")
strBuilder7 = StrBuilder(32)
strBuilder8 = strBuilder7.append(JLong(0))
strBuilder9 = strBuilder2.replaceAll(JObject(None, JClass("java.lang.String")), "`F")
strBuilder_StrBuilderWriter0 = strBuilder6.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder3.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("`F", 32, 32)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2403
# --- translated method: test2403 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder2 = StrBuilder(20)
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strBuilder3 = strBuilder2.replaceFirst(strMatcher0, "")
strBuilder4 = strBuilder2.deleteAll("~4}V{]")
int0 = 20
strBuilder5 = StrBuilder(20)
strBuilder6 = strBuilder2.append(3)
int1 = strBuilder2.lastIndexOf('1')
strBuilder7 = strBuilder2.replaceAll(">", "")
strBuilder8 = StrBuilder(0)
strBuilder9 = StrBuilder("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 3
strBuilder9.charAt(3)
} catch(Throwable t) {
verifyOracleException(t)

# Test 358
# --- translated method: test358 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader1 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader1.read()
strBuilder3 = strBuilder1.deleteAll_original("length must be valid")
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 32
strBuilder4.insert(32, JFloat(32))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2439
# --- translated method: test2439 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader0.read()
strBuilder3 = strBuilder1.deleteAll("j")
strBuilder4 = strBuilder3.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder5 = strBuilder0.deleteAll_original("j")
strBuilder6 = strBuilder4.replaceAll(".1", "user.region")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder7 = StrBuilder("length must be valid")
strBuilder_StrBuilderWriter1 = strBuilder7.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1670
# --- translated method: test1670 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
string0 = strBuilder0.midString((-1210), 39)
int0 = StrBuilder.CAPACITY
strBuilder2 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder()
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder1.append(32)
strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz")
strBuilder8 = StrBuilder("H.0")
int2 = strBuilder8.lastIndexOf('#')
strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur")
strBuilder10 = StrBuilder((-1958))
strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|")
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("J@b", 174, 39)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1470
# --- translated method: test1470 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("^]9o")
string0 = "org.apache.commons.lang.text.StrBuilder"
strBuilder2 = strBuilder1.deleteFirst("org.apache.commons.lang.text.StrBuilder")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder2.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder3 = strBuilder0.deleteAll("RrSO")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder_StrBuilderWriter0.close()
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strBuilder4 = strBuilder1.replaceAll("java.specification.version", "RrSO")
strBuilder5 = StrBuilder((-592))
strBuilder6 = strBuilder2.replaceAll("", "")
strBuilder_StrBuilderWriter1 = strBuilder2.StrBuilderWriter()
strBuilder_StrBuilderWriter2 = strBuilder4.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter2.write("RrSO", (-2010), (-755))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1155
# --- translated method: test1155 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
int0 = strBuilder1.indexOf("pHKe ")
strBuilder2 = strBuilder1.reverse()
writer0 = strBuilder1.asWriter()
strBuilder3 = strBuilder1.append('^')
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder4 = strBuilder2.deleteAll(strMatcher0)
strBuilder5 = strBuilder3.minimizeCapacity()
strBuilder6 = strBuilder3.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder7 = strBuilder2.replaceAll_original("pHKe ", "pHKe ")
strBuilder8 = strBuilder6.deleteAll('t')
strBuilder9 = StrBuilder("pHKe ")
strBuilder_StrBuilderWriter0 = strBuilder9.StrBuilderWriter()
charArray0 = new char[4]
charArray0[0] = '^'
charArray0[1] = '^'
charArray0[2] = 't'
charArray0[3] = 't'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: -1
strBuilder_StrBuilderWriter0.write(charArray0, (-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 711
# --- translated method: test711 ---
strBuilder0 = StrBuilder("`6 ")
stringBuffer0 = strBuilder0.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder1 = strBuilder0.deleteAll("`6 ")
strBuilder2 = StrBuilder(32)
strBuilder3 = strBuilder0.append(32)
strBuilder4 = strBuilder1.deleteAll("user.region")
strBuilder5 = strBuilder2.deleteAll_original("1.1")
strBuilder6 = strBuilder1.replaceAll(JObject(None, JClass("java.lang.String")), "user.region")
strBuilder7 = StrBuilder(32)
strBuilder8 = strBuilder7.append(JLong(0))
strBuilder9 = strBuilder2.replaceAll(JObject(None, JClass("java.lang.String")), "user.region")
strBuilder_StrBuilderWriter0 = strBuilder6.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder3.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("user.region", 32, 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 698
# --- translated method: test698 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
charArray0 = new char[6]
charArray0[0] = '('
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
strBuilder3 = StrBuilder((-977))
strBuilder4 = StrBuilder()
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder1.replaceAll("l", "")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 240
strBuilder2.insert(240, JFloat(32))
} catch(Throwable t) {
verifyOracleException(t)

# Test 633
# --- translated method: test633 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder(114)
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder3.replaceAll("", "")
strBuilder7 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 102
strBuilder8.insert(102, charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 218
# --- translated method: test218 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder_StrBuilderWriter0.close()
strMatcher_CharMatcher0 = CharMatcher('\'')
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getIgnoredMatcher()
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder3 = strBuilder1.replaceFirst("|h lZME_}W~, >", "|h lZME_}W~, >")
strBuilder4 = strBuilder1.deleteAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -4045
strBuilder4.insert((-4045), 32)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2235
# --- translated method: test2235 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = strBuilder0.deleteAll("user.region")
strBuilder4 = strBuilder3.deleteAll_original("1.1")
strBuilder5 = strBuilder4.deleteAll("user.region")
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder4.deleteAll("c{`&*)|FI;")
strBuilder8 = strBuilder5.replaceAll("c{`&*)|FI;", "")
strBuilder9 = StrBuilder(57)
strBuilder10 = StrBuilder(57)
strBuilder11 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrMatcher$CharMatcher", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder_StrBuilderWriter0 = strBuilder10.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("org.apache.commons.lang.text.StrMatcher$CharMatcher", (-4133), 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1934
# --- translated method: test1934 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = StrBuilder(2458)
strBuilder4 = strBuilder1.append((-2364))
strBuilder5 = strBuilder2.deleteAll("', has a length less than 2")
strBuilder6 = strBuilder5.deleteAll_original("1.1")
strBuilder7 = strBuilder3.replaceAll("', has a length less than 2", "")
strBuilder8 = StrBuilder(32)
strBuilder9 = StrBuilder()
strBuilder10 = strBuilder9.append((JLong(-2576)))
strBuilder11 = strBuilder6.replaceAll("user.region", "")
strBuilder_StrBuilderWriter0 = strBuilder7.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder2.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("org.apache.commons.lang.text.StrBuilder", (-165), (-165))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1883
# --- translated method: test1883 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader0.read()
strBuilder3 = strBuilder1.deleteAll("s[5")
strBuilder4 = strBuilder3.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder5 = strBuilder0.deleteAll_original("s[5")
strBuilder6 = strBuilder4.replaceAll("1.1", "user.region")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder7 = StrBuilder("length must be valid")
strBuilder_StrBuilderWriter1 = strBuilder7.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1339
# --- translated method: test1339 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
string0 = strBuilder0.midString((-1210), 39)
int0 = StrBuilder.CAPACITY
strBuilder2 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder()
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder3.replaceAll("", "")
strBuilder7 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 102
strBuilder8.insert(102, charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2163
# --- translated method: test2163 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
string0 = strBuilder0.midString((-1210), 39)
int0 = StrBuilder.CAPACITY
strBuilder2 = StrBuilder("org.apache.commons.lang.text.StrTokeniz")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder()
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder1.append(32)
strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz")
strBuilder8 = StrBuilder("H.0")
int2 = strBuilder8.lastIndexOf('#')
strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur")
strBuilder10 = StrBuilder((-1958))
strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|")
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("J@b", 174, 39)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2491
# --- translated method: test2491 ---
strBuilder0 = StrBuilder("`F")
stringBuffer0 = strBuilder0.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder1 = strBuilder0.deleteAll("`F")
strBuilder2 = StrBuilder(32)
strBuilder3 = strBuilder0.append(32)
strBuilder4 = strBuilder1.deleteAll("`F")
strBuilder5 = strBuilder2.deleteAll_original("1.1")
strBuilder6 = strBuilder1.replaceAll(JObject(None, JClass("java.lang.String")), "`F")
strBuilder7 = StrBuilder(32)
strBuilder8 = strBuilder7.append(JLong(0))
strBuilder9 = strBuilder2.replaceAll(JObject(None, JClass("java.lang.String")), "`F")
strBuilder_StrBuilderWriter0 = strBuilder6.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder3.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("`F", 32, 32)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2403
# --- translated method: test2403 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder2 = StrBuilder(20)
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strBuilder3 = strBuilder2.replaceFirst(strMatcher0, "")
strBuilder4 = strBuilder2.deleteAll("~4}V{]")
int0 = 20
strBuilder5 = StrBuilder(20)
strBuilder6 = strBuilder2.append(3)
int1 = strBuilder2.lastIndexOf('1')
strBuilder7 = strBuilder2.replaceAll(">", "")
strBuilder8 = StrBuilder(0)
strBuilder9 = StrBuilder("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 3
strBuilder9.charAt(3)
} catch(Throwable t) {
verifyOracleException(t)

# Test 358
# --- translated method: test358 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader1 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader1.read()
strBuilder3 = strBuilder1.deleteAll_original("length must be valid")
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 32
strBuilder4.insert(32, JFloat(32))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2439
# --- translated method: test2439 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader0.read()
strBuilder3 = strBuilder1.deleteAll("j")
strBuilder4 = strBuilder3.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder5 = strBuilder0.deleteAll_original("j")
strBuilder6 = strBuilder4.replaceAll(".1", "user.region")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder7 = StrBuilder("length must be valid")
strBuilder_StrBuilderWriter1 = strBuilder7.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1670
# --- translated method: test1670 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
string0 = strBuilder0.midString((-1210), 39)
int0 = StrBuilder.CAPACITY
strBuilder2 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder()
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder1.append(32)
strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz")
strBuilder8 = StrBuilder("H.0")
int2 = strBuilder8.lastIndexOf('#')
strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur")
strBuilder10 = StrBuilder((-1958))
strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|")
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("J@b", 174, 39)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1934
# --- translated method: test1934 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = StrBuilder(2458)
strBuilder4 = strBuilder1.append((-2364))
strBuilder5 = strBuilder2.deleteAll("', has a length less than 2")
strBuilder6 = strBuilder5.deleteAll_original("1.1")
strBuilder7 = strBuilder3.replaceAll("', has a length less than 2", "")
strBuilder8 = StrBuilder(32)
strBuilder9 = StrBuilder()
strBuilder10 = strBuilder9.append((JLong(-2576)))
strBuilder11 = strBuilder6.replaceAll("user.region", "")
strBuilder_StrBuilderWriter0 = strBuilder7.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder2.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("org.apache.commons.lang.text.StrBuilder", (-165), (-165))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1883
# --- translated method: test1883 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader0.read()
strBuilder3 = strBuilder1.deleteAll("s[5")
strBuilder4 = strBuilder3.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder5 = strBuilder0.deleteAll_original("s[5")
strBuilder6 = strBuilder4.replaceAll("1.1", "user.region")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder7 = StrBuilder("length must be valid")
strBuilder_StrBuilderWriter1 = strBuilder7.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1339
# --- translated method: test1339 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
string0 = strBuilder0.midString((-1210), 39)
int0 = StrBuilder.CAPACITY
strBuilder2 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder()
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder3.replaceAll("", "")
strBuilder7 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 102
strBuilder8.insert(102, charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2163
# --- translated method: test2163 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
string0 = strBuilder0.midString((-1210), 39)
int0 = StrBuilder.CAPACITY
strBuilder2 = StrBuilder("org.apache.commons.lang.text.StrTokeniz")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder()
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder1.append(32)
strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz")
strBuilder8 = StrBuilder("H.0")
int2 = strBuilder8.lastIndexOf('#')
strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur")
strBuilder10 = StrBuilder((-1958))
strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|")
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("J@b", 174, 39)

# Test 2491
# --- translated method: test2491 ---
strBuilder0 = StrBuilder("`F")
stringBuffer0 = strBuilder0.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder1 = strBuilder0.deleteAll("`F")
strBuilder2 = StrBuilder(32)
strBuilder3 = strBuilder0.append(32)
strBuilder4 = strBuilder1.deleteAll("`F")
strBuilder5 = strBuilder2.deleteAll_original("1.1")
strBuilder6 = strBuilder1.replaceAll(JObject(None, JClass("java.lang.String")), "`F")
strBuilder7 = StrBuilder(32)
strBuilder8 = strBuilder7.append(JLong(0))
strBuilder9 = strBuilder2.replaceAll(JObject(None, JClass("java.lang.String")), "`F")
strBuilder_StrBuilderWriter0 = strBuilder6.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder3.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("`F", 32, 32)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2403
# --- translated method: test2403 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder2 = StrBuilder(20)
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strBuilder3 = strBuilder2.replaceFirst(strMatcher0, "")
strBuilder4 = strBuilder2.deleteAll("~4}V{]")
int0 = 20
strBuilder5 = StrBuilder(20)
strBuilder6 = strBuilder2.append(3)
int1 = strBuilder2.lastIndexOf('1')
strBuilder7 = strBuilder2.replaceAll(">", "")
strBuilder8 = StrBuilder(0)
strBuilder9 = StrBuilder("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 3
strBuilder9.charAt(3)
} catch(Throwable t) {
verifyOracleException(t)

# Test 358
# --- translated method: test358 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader1 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader1.read()
strBuilder3 = strBuilder1.deleteAll_original("length must be valid")
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 32
strBuilder4.insert(32, JFloat(32))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2439
# --- translated method: test2439 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader0.read()
strBuilder3 = strBuilder1.deleteAll("j")
strBuilder4 = strBuilder3.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder5 = strBuilder0.deleteAll_original("j")
strBuilder6 = strBuilder4.replaceAll(".1", "user.region")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder7 = StrBuilder("length must be valid")
strBuilder_StrBuilderWriter1 = strBuilder7.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1670
# --- translated method: test1670 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
string0 = strBuilder0.midString((-1210), 39)
int0 = StrBuilder.CAPACITY
strBuilder2 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder()
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder1.append(32)
strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz")
strBuilder8 = StrBuilder("H.0")
int2 = strBuilder8.lastIndexOf('#')
strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur")
strBuilder10 = StrBuilder((-1958))
strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|")
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("J@b", 174, 39)

# Test 1470
# --- translated method: test1470 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("^]9o")
string0 = "org.apache.commons.lang.text.StrBuilder"
strBuilder2 = strBuilder1.deleteFirst("org.apache.commons.lang.text.StrBuilder")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder2.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder3 = strBuilder0.deleteAll("RrSO")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder_StrBuilderWriter0.close()
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strBuilder4 = strBuilder1.replaceAll("java.specification.version", "RrSO")
strBuilder5 = StrBuilder((-592))
strBuilder6 = strBuilder2.replaceAll("", "")
strBuilder_StrBuilderWriter1 = strBuilder2.StrBuilderWriter()
strBuilder_StrBuilderWriter2 = strBuilder4.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter2.write("RrSO", (-2010), (-755))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1155
# --- translated method: test1155 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
int0 = strBuilder1.indexOf("pHKe ")
strBuilder2 = strBuilder1.reverse()
writer0 = strBuilder1.asWriter()
strBuilder3 = strBuilder1.append('^')
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder4 = strBuilder2.deleteAll(strMatcher0)
strBuilder5 = strBuilder3.minimizeCapacity()
strBuilder6 = strBuilder3.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder7 = strBuilder2.replaceAll_original("pHKe ", "pHKe ")
strBuilder8 = strBuilder6.deleteAll('t')
strBuilder9 = StrBuilder("pHKe ")
strBuilder_StrBuilderWriter0 = strBuilder9.StrBuilderWriter()
charArray0 = new char[4]
charArray0[0] = '^'
charArray0[1] = '^'
charArray0[2] = 't'
charArray0[3] = 't'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: -1
strBuilder_StrBuilderWriter0.write(charArray0, (-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 711
# --- translated method: test711 ---
strBuilder0 = StrBuilder("`6 ")
stringBuffer0 = strBuilder0.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder1 = strBuilder0.deleteAll("`6 ")
strBuilder2 = StrBuilder(32)
strBuilder3 = strBuilder0.append(32)
strBuilder4 = strBuilder1.deleteAll("user.region")
strBuilder5 = strBuilder2.deleteAll_original("1.1")
strBuilder6 = strBuilder1.replaceAll(JObject(None, JClass("java.lang.String")), "user.region")
strBuilder7 = StrBuilder(32)
strBuilder8 = strBuilder7.append(JLong(0))
strBuilder9 = strBuilder2.replaceAll(JObject(None, JClass("java.lang.String")), "user.region")
strBuilder_StrBuilderWriter0 = strBuilder6.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder3.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter1.write("user.region", 32, 9)
} catch(Throwable t) {
verifyOracleException(t)

# Test 698
# --- translated method: test698 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
charArray0 = new char[6]
charArray0[0] = '('
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
strBuilder3 = StrBuilder((-977))
strBuilder4 = StrBuilder()
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder1.replaceAll("l", "")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 240
strBuilder2.insert(240, JFloat(32))
} catch(Throwable t) {
verifyOracleException(t)

# Test 633
# --- translated method: test633 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.getContent()
strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder3.deleteAll("")
charArray0 = new char[5]
charArray0[0] = 'M'
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray1 = strBuilder4.getChars(charArray0)
strBuilder5 = StrBuilder(114)
int1 = strBuilder0.lastIndexOf('(')
strBuilder6 = strBuilder3.replaceAll("", "")
strBuilder7 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 102
strBuilder8.insert(102, charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 9
# --- translated method: test9 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
charArray0 = new char[6]
charArray0[0] = '('
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
strBuilder3 = StrBuilder((-977))
strBuilder4 = strBuilder0.append(43)
strBuilder5 = strBuilder3.deleteAll("")
int1 = strBuilder1.lastIndexOf('(')
strBuilder6 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrTokenizer", "w~=s;uW")
strBuilder7 = StrBuilder((-1))
strBuilder8 = strBuilder5.replaceAll("dJy~(N~sV\u0002 P,u'I>", "[Defects4J_BugReport_Violation]")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("", (-501), 110)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
charArray0 = new char[6]
charArray0[0] = '('
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
charArray0[4] = '('
charArray0[5] = '('
string0 = strBuilder2.substring(32)
strBuilder3 = StrBuilder("[Defects4J_BugReport_Violation]")
strBuilder4 = strBuilder0.replaceAll("", "okeizer")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1676
strBuilder1.insert((-1676), charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader1 = strBuilder0.StrBuilderReader()
int0 = StrBuilder.CAPACITY
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader1.read()
strBuilder3 = strBuilder1.deleteAll_original("length must be valid")
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 32
strBuilder4.insert(32, JFloat(32))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4056
# --- translated method: test4056 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.append(102)
strBuilder4 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
boolean0 = strBuilder0.contains("java.awt.fonts")
strMatcher_CharMatcher0 = CharMatcher('7')
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder5.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
strBuilder7 = strBuilder0.deleteAll("java.awt.fonts")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 119
strBuilder1.insert(119, JObject(strBuilder1, JClass("java.lang.Object")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3858
# --- translated method: test3858 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
boolean0 = strBuilder0.contains("java.awt.fonts")
strMatcher_CharMatcher0 = CharMatcher('7')
string0 = "_6TGb/zm0P~Hw"
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder4.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
strBuilder6 = strBuilder0.deleteAll("java.awt.fonts")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 119
strBuilder1.insert(119, JObject(strBuilder1, JClass("java.lang.Object")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3844
# --- translated method: test3844 ---
strBuilder0 = StrBuilder("javaawt.fonts")
strBuilder1 = strBuilder0.replaceAll("javaawt.fonts", "java.vm.specification.vendor")
reader0 = strBuilder1.asReader()
strBuilder2 = StrBuilder()
string0 = "BV@D_32"
boolean0 = strBuilder2.contains("BV@D_32")
strMatcher_CharMatcher0 = CharMatcher('7')
strTokenizer0 = StrTokenizer.getTSVInstance((char[]) None)
strTokenizer1 = StrTokenizer.getCSVInstance("ptefPg-`hzxWRDX")
strBuilder3 = strBuilder0.appendWithSeparators(JObject(strTokenizer1, JClass("java.util.Iterator")), "mMg*u9I~NPU%Fu;n\"t`")
strBuilder4 = strBuilder3.appendNewLine()
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder2.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "")
strBuilder7 = strBuilder2.deleteAll("BV@D_32")
strBuilder8 = StrBuilder()
strBuilder9 = strBuilder7.appendFixedWidthPadRight(JObject(strBuilder8, JClass("java.lang.Object")), (-1510), '7')
strBuilder10 = StrBuilder()
strBuilder11 = strBuilder7.append((char[]) None)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 5
strBuilder8.deleteCharAt(5)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3733
# --- translated method: test3733 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
strBuilder4 = StrBuilder()
boolean0 = strBuilder4.contains("java.awt.fonts")
strMatcher_CharMatcher0 = CharMatcher('7')
strTokenizer0 = StrTokenizer.getTSVInstance((char[]) None)
strBuilder5 = strBuilder3.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "_6TGb/zm0P~Hw")
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder6.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
strBuilder8 = strBuilder4.deleteAll("java.awt.fonts")
strBuilder9 = strBuilder0.replaceAll("java.awt.fonts", "4.1")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -4086
strBuilder4.validateIndex((-4086))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2703
# --- translated method: test2703 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
boolean0 = strBuilder0.contains("java.awt.fonts")
strMatcher_CharMatcher0 = CharMatcher('7')
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder4.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
strBuilder6 = strBuilder0.deleteAll("java.awt.fonts")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 119
strBuilder1.insert(119, JObject(strBuilder1, JClass("java.lang.Object")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2499
# --- translated method: test2499 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
strBuilder4 = StrBuilder()
boolean0 = strBuilder4.contains("java.awt.fonts")
strMatcher_CharMatcher0 = CharMatcher('7')
strTokenizer0 = StrTokenizer.getTSVInstance((char[]) None)
strBuilder5 = strBuilder3.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "_6TGb/zm0P~Hw")
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder6.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
strBuilder8 = strBuilder4.deleteAll("java.awt.fonts")
strBuilder9 = strBuilder2.appendFixedWidthPadRight(JObject("java.awt.fonts", JClass("java.lang.Object")), (-1510), 'A')
strBuilder10 = StrBuilder()
strBuilder11 = strBuilder4.append((char[]) None)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2
strBuilder8.deleteCharAt(2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 576
# --- translated method: test576 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder2 = strBuilder0.reverse()
int0 = 0
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("AKYmU\"c[i|bJ")
int1 = strBuilder1.indexOf(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), 3)
strBuilder3 = strBuilder1.deleteAll('d')
string0 = ";LU:'sYBqV"
strBuilder4 = strBuilder2.replaceFirst(";LU:'sYBqV", ";LU:'sYBqV")
int2 = (-1531)
int3 = (-1251)
charArray0 = new char[0]
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: -1251
strBuilder_StrBuilderWriter0.write(charArray0, (-1531), (-1251))
} catch(Throwable t) {
verifyOracleException(t)

# Test 94
# --- translated method: test94 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append(0.0)
int0 = 0
strBuilder2 = strBuilder0.ensureCapacity(0)
strMatcher0 = StrMatcher.commaMatcher()
int1 = strBuilder1.lastIndexOf(strMatcher0, 0)
int2 = 117
strBuilder3 = strBuilder1.insert(0, 117)
strBuilder4 = strBuilder3.deleteAll("Y[2JDcw8e[XH9\",~:")
int3 = 0
strBuilder5 = strBuilder1.ensureCapacity(0)
int4 = 0
charArray0 = new char[3]
charArray0[0] = '8'
charArray0[1] = '/'
charArray0[2] = 'A'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 117
strBuilder5.deleteCharAt(117)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3182
# --- translated method: test3182 ---
string0 = ""
strBuilder0 = StrBuilder("")
int0 = 83
charArray0 = new char[2]
charArray0[0] = '4'
strMatcher0 = None
strBuilder1 = strBuilder0.replaceFirst(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), "os.arch")
strBuilder2 = strBuilder1.deleteAll(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder3 = strBuilder1.deleteAll_original("T(L?smE-<+DYriGA")
charArray0[1] = '{'
int1 = 1
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 83
strBuilder0.insert(83, charArray0, 1, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1151
# --- translated method: test1151 ---
strBuilder0 = StrBuilder(47)
string0 = strBuilder0.toString()
strBuilder1 = strBuilder0.append((JLong(-1)))
reader0 = strBuilder1.asReader()
strBuilder2 = strBuilder0.deleteAll("startIndex must be valid")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2943
strBuilder1.insert(2943, "startIndex must be valid")
} catch(Throwable t) {
verifyOracleException(t)

# Test 70
# --- translated method: test70 ---
strBuilder0 = StrBuilder()
stringBuffer0 = strBuilder0.toStringBuffer()
strBuilder1 = strBuilder0.replaceAll("N&)zxc\"I}Tdi=9,Z", "Vx!ybk=][&FDom(|0[")
int0 = 786
writer0 = strBuilder0.asWriter()
strTokenizer0 = StrTokenizer.getTSVInstance()
strBuilder2 = strBuilder0.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "")
string0 = strBuilder0.substring(0, 786)
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.close()
strBuilder3 = strBuilder0.replace(0, 0, "")
strBuilder4 = strBuilder1.append(4252)
objectArray0 = JArray(JClass("java.lang.Object"))(0)
strBuilder5 = strBuilder0.appendWithSeparators(objectArray0, "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
charArray0 = new char[7]
charArray0[0] = 'S'
charArray0[1] = 'D'
charArray0[2] = 'k'
charArray0[3] = '?'
charArray0[4] = '`'
charArray0[5] = ''
charArray0[6] = '6'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2825
strBuilder0.getChars((-2825), 0, charArray0, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1151
# --- translated method: test1151 ---
strBuilder0 = StrBuilder(47)
string0 = strBuilder0.toString()
strBuilder1 = strBuilder0.append((JLong(-1)))
reader0 = strBuilder1.asReader()
strBuilder2 = strBuilder0.deleteAll("startIndex must be valid")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2943
strBuilder1.insert(2943, "startIndex must be valid")
} catch(Throwable t) {
verifyOracleException(t)

# Test 980
# --- translated method: test980 ---
strBuilder0 = StrBuilder(963)
boolean0 = strBuilder0.contains('e')
strBuilder1 = strBuilder0.replaceAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter", "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter")
strBuilder2 = strBuilder1.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter")
objectArray0 = JArray(JClass("java.lang.Object"))(5)
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
objectArray0[0] = object0
objectArray0[1] = JObject(strBuilder1, JClass("java.lang.Object"))
objectArray0[2] = JObject(strBuilder1, JClass("java.lang.Object"))
objectArray0[3] = JObject(strBuilder0, JClass("java.lang.Object"))
objectArray0[4] = JObject(strBuilder1, JClass("java.lang.Object"))
strBuilder3 = strBuilder0.appendWithSeparators(objectArray0, "")
int0 = strBuilder1.length()
strMatcher_StringMatcher0 = StringMatcher("")
strBuilder4 = strBuilder3.appendWithSeparators(objectArray0, "j$JY-q")
strBuilder5 = strBuilder4.deleteAll("C!RRn5")
strBuilder6 = strBuilder4.deleteFirst("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(3346)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1811
# --- translated method: test1811 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
stringBuffer1 = StringBuffer(stringBuffer0)
strBuilder1 = strBuilder0.deleteFirst(JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder0.setLength(963)
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder3 = strBuilder0.deleteAll("@l<,cl_/inHcuq")
string1 = strBuilder3.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("eUlUpTq\"JV")
strBuilder4 = strBuilder3.deleteFirst("")
strBuilder5 = StrBuilder(116)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder5.substring(29)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1006
# --- translated method: test1006 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("StrTokenizer[not tokenized yet]")
strBuilder5 = strBuilder3.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Invalid offset: ", 117, 3832, 117)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1722
# --- translated method: test1722 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder1 = strBuilder0.deleteAll("F){LE[A\"n6/rU,_$s")
strBuilder2 = StrBuilder("F){LE[A\"n6/rU,_$s")
strBuilder3 = strBuilder2.append(JObject("y-Q*w5:D", JClass("java.lang.Object")))
strBuilder4 = strBuilder3.replaceAll("AXUk", "y-Q*w5:D")
reader0 = strBuilder0.asReader()
strBuilder5 = strBuilder1.replaceAll_original("OS/2", "AXUk")
strBuilder2.validateIndex(2)
strBuilder6 = StrBuilder(2)
strBuilder7 = StrBuilder()
string0 = strBuilder7.rightString(0)
strBuilder8 = strBuilder1.replaceFirst("kn1g(!}A)Qb,*B)i@+@", "Caught a SecurityException reading the system property '")
stringBuffer0 = StringBuffer()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder7.append(stringBuffer0, 30, (-718))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1593
# --- translated method: test1593 ---
strBuilder0 = StrBuilder(0)
strBuilder1 = strBuilder0.append(False)
strBuilder2 = strBuilder1.append(strBuilder0, 0, 0)
strBuilder3 = strBuilder0.replaceAll_original(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
char0 = strBuilder1.charAt(0)
strBuilder4 = strBuilder3.deleteFirst(JObject(None, JClass("java.lang.String")))
int0 = 13
strBuilder5 = strBuilder0.setLength(327)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder6 = strBuilder2.deleteAll("7B=0")
string0 = strBuilder1.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
strMatcher_StringMatcher0 = None
strMatcher_StringMatcher0 = StringMatcher(JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1852
# --- translated method: test1852 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(503)
strBuilder2 = strBuilder1.deleteAll_original("#:LP")
int0 = strBuilder2.length()
strBuilder3 = strBuilder0.appendWithSeparators((Object[]) None, "")
strBuilder4 = strBuilder2.deleteAll("?!`")
charArray0 = new char[0]
strBuilder5 = strBuilder4.append(charArray0)
strBuilder6 = strBuilder3.deleteFirst("Bg056J")
strBuilder7 = StrBuilder((-2570))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.substring(982)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1659
# --- translated method: test1659 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setDelimiterString("StrTokenizer[not tokenized yet]")
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst("")
int0 = 862
strBuilder3 = strBuilder1.setLength(862)
strBuilder_StrBuilderTokenizer1 = strBuilder1.StrBuilderTokenizer()
strBuilder4 = strBuilder3.deleteAll("MNyIE)n]p&;bW}T")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1554
strBuilder4.charAt(1554)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1593
# --- translated method: test1593 ---
strBuilder0 = StrBuilder(0)
strBuilder1 = strBuilder0.append(False)
strBuilder2 = strBuilder1.append(strBuilder0, 0, 0)
strBuilder3 = strBuilder0.replaceAll_original(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
char0 = strBuilder1.charAt(0)
strBuilder4 = strBuilder3.deleteFirst(JObject(None, JClass("java.lang.String")))
int0 = 13
strBuilder5 = strBuilder0.setLength(327)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder6 = strBuilder2.deleteAll("7B=0")
string0 = strBuilder1.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder4.StrBuilderWriter()
strMatcher_StringMatcher0 = None
strMatcher_StringMatcher0 = StringMatcher(JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1852
# --- translated method: test1852 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(503)
strBuilder2 = strBuilder1.deleteAll_original("#:LP")
int0 = strBuilder2.length()
strBuilder3 = strBuilder0.appendWithSeparators((Object[]) None, "")
strBuilder4 = strBuilder2.deleteAll("?!`")
charArray0 = new char[0]
strBuilder5 = strBuilder4.append(charArray0)
strBuilder6 = strBuilder3.deleteFirst("Bg056J")
strBuilder7 = StrBuilder((-2570))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.substring(982)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1659
# --- translated method: test1659 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setDelimiterString("StrTokenizer[not tokenized yet]")
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst("")
int0 = 862
strBuilder3 = strBuilder1.setLength(862)
strBuilder_StrBuilderTokenizer1 = strBuilder1.StrBuilderTokenizer()
strBuilder4 = strBuilder3.deleteAll("MNyIE)n]p&;bW}T")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1554
strBuilder4.charAt(1554)

# Test 1245
# --- translated method: test1245 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder3 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject("StrTokenizer[not tokenized yet]", JClass("java.lang.Object"))
objectArray0[1] = JObject(strBuilder3, JClass("java.lang.Object"))
objectArray0[2] = JObject(strBuilder3, JClass("java.lang.Object"))
objectArray0[3] = JObject("StrTokenizer[not tokenized yet]", JClass("java.lang.Object"))
objectArray0[4] = JObject(strBuilder3, JClass("java.lang.Object"))
strBuilder4 = strBuilder0.appendWithSeparators(objectArray0, "")
int0 = strBuilder0.length()
strBuilder5 = StrBuilder("")
strBuilder6 = strBuilder5.deleteFirst("^i!pXe")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder6.substring(4005)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1120
# --- translated method: test1120 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("@l<,cl_/inHcuq")
strBuilder3 = strBuilder0.setLength(13)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder0.deleteAll("Bg056J")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("")
strBuilder5 = strBuilder3.deleteFirst(JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(39)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1254
# --- translated method: test1254 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", JClass("CharSequence")))
strBuilder1 = strBuilder0.deleteFirst("@l<,cl_/inHcuq")
strBuilder2 = strBuilder0.setLength(13)
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder3 = strBuilder0.deleteAll("Bg056J")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("")
strBuilder4 = strBuilder2.deleteFirst(JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.substring(39)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1810
# --- translated method: test1810 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder((-1377))
boolean0 = strBuilder1.contains('.')
strBuilder2 = strBuilder1.replaceAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter", "/SfF1dMcU<z}zP[Se")
strBuilder3 = strBuilder2.deleteAll_original("J{")
int0 = strBuilder1.length()
strBuilder4 = strBuilder3.appendWithSeparators((Object[]) None, "")
strBuilder5 = strBuilder0.deleteAll("?!`")
strBuilder6 = strBuilder3.deleteFirst(JObject(None, JClass("java.lang.String")))
strBuilder7 = StrBuilder(0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1377
strBuilder7.substring((-1377))
} catch(Throwable t) {
verifyOracleException(t)

# Test 967
# --- translated method: test967 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst("")
int0 = 862
strBuilder3 = strBuilder1.setLength(862)
strBuilder_StrBuilderTokenizer1 = strBuilder1.StrBuilderTokenizer()
strBuilder4 = strBuilder3.deleteAll("MNyIE)n]p&;bW}T")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1554
strBuilder4.charAt(1554)

# Test 1945
# --- translated method: test1945 ---
strBuilder0 = StrBuilder(13)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder4 = strBuilder3.setLength(3996)
strBuilder_StrBuilderTokenizer1 = strBuilder2.StrBuilderTokenizer()
strBuilder5 = strBuilder3.deleteAll("4.1")
strBuilder6 = StrBuilder(3996)
string1 = strBuilder5.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("java.home")
int0 = (-564)
strBuilder7 = StrBuilder((-564))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder7.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), JObject(None, JClass("java.lang.String")), 3996, 3996, (-361))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1160
# --- translated method: test1160 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("@l<,cl_/inHcuq")
strBuilder3 = strBuilder0.setLength(13)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder0.deleteAll("Bg056J")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
strBuilder5 = strBuilder3.appendWithSeparators(objectArray0, "A3tnTc*[|8!l1p3|")
strBuilder6 = strBuilder2.deleteAll("A3tnTc*[|8!l1p3|")
strBuilder7 = strBuilder3.deleteFirst("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder2.substring(92)
} catch(Throwable t) {
verifyOracleException(t)

# Test 681
# --- translated method: test681 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("@l<,cl_/inHcuq")
strBuilder3 = strBuilder0.setLength(13)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder0.deleteAll("Bg056J")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("")
int0 = 2
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "", 19, 108, 2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 618
# --- translated method: test618 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteAll("y-Q*w5:D")
strBuilder2 = strBuilder1.append(JObject(strBuilder0, JClass("java.lang.Object")))
strBuilder3 = strBuilder0.replaceAll("Bg056J", "#:LP")
reader0 = strBuilder0.asReader()
strBuilder4 = strBuilder0.replaceAll_original("Bg056J", "end < start")
strBuilder3.validateIndex(0)
strBuilder5 = strBuilder3.appendNewLine()
string0 = strBuilder3.rightString(0)
strBuilder6 = strBuilder1.replaceFirst("org.apache.commons.lang.text.StrBuilder", "3t@H4xv4UR[O65")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("y-Q*w5:D", JClass("java.lang.Object"))
strBuilder7 = strBuilder6.appendWithSeparators(objectArray0, "7=b5n+gX%")
strBuilder8 = strBuilder4.deleteAll("#:LP")
strBuilder9 = strBuilder5.deleteFirst("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder8.substring(92)
} catch(Throwable t) {
verifyOracleException(t)

# Test 250
# --- translated method: test250 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder3 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder4 = StrBuilder("Invalid offset: ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1629
strBuilder4.insert((-1629), False)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6_dup1 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("StrTokenizer[not tokenized yet]")
strBuilder5 = strBuilder3.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Invalid offset: ", 117, 3832, 117)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2007
# --- translated method: test2007 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder3 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strMatcher_StringMatcher0 = StringMatcher("StrTokenizer[not tokenized yet]")
strBuilder4 = strBuilder2.setLength(3765)
strBuilder5 = strBuilder4.deleteAll("OS/2")
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
strBuilder4.deleteFirst("StrTokenizer[not tokenized yet]")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2215
# --- translated method: test2215 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder0.StrBuilderTokenizer()
string0 = None
strBuilder1 = strBuilder0.deleteFirst(JObject(None, JClass("java.lang.String")))
int0 = 2133
strBuilder2 = strBuilder0.setLength(2133)
strBuilder3 = StrBuilder(2133)
strBuilder4 = strBuilder0.deleteAll("java.vm.vendor")
string1 = strBuilder3.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strMatcher_StringMatcher0 = None
strMatcher_StringMatcher0 = StringMatcher(JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 513
# --- translated method: test513 ---
strBuilder0 = StrBuilder("oDXCOECz!&dv")
strBuilder1 = strBuilder0.append(False)
strBuilder2 = strBuilder0.deleteAll("d/n&T;dlN~bM`S")
int0 = (-1535)
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.next()
strBuilder3 = strBuilder2.appendFixedWidthPadLeft(JObject("oDXCOECz!&dvfalse", JClass("java.lang.Object")), (-1535), '-')
strBuilder4 = strBuilder1.deleteFirst("")
int1 = (-2022)
string0 = strBuilder0.midString((-1535), 18)
strBuilder5 = StrBuilder("Invalid offset: ")
strBuilder6 = strBuilder5.appendFixedWidthPadRight((-3363), (-1535), 'A')
boolean0 = strBuilder5.equalsIgnoreCase(strBuilder6)
strBuilder7 = strBuilder1.clear()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -921
strBuilder4.insert((-921), True)
} catch(Throwable t) {
verifyOracleException(t)
