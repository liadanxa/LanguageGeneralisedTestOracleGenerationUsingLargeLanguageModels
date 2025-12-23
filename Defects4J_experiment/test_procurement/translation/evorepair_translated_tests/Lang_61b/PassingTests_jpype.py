# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_61b\PassingTests.java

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

# Test 5062
# --- translated method: test5062 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
strBuilder1 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder0.append(JDouble(1))
strBuilder3 = strBuilder0.setLength(7)
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
writer0 = strBuilder4.asWriter()
string0 = strBuilder1.leftString(1766)
int0 = strBuilder1.hashCode()
strBuilder5 = strBuilder0.append((-373.5))
strBuilder6 = strBuilder2.appendPadding(97, ')')
int1 = strBuilder1.indexOf("{8~|^yL<{<Ag`,g", 1766)
charArray0 = new char[7]
charArray0[0] = ')'
charArray0[1] = ')'
charArray0[2] = ')'
charArray0[3] = ')'
charArray0[4] = ')'
charArray0[5] = ')'
charArray0[6] = ')'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 481
strBuilder5.insert(481, charArray0)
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

# Test 4648
# --- translated method: test4648 ---
strBuilder0 = StrBuilder("-!RdDM ~/pd}<")
string0 = strBuilder0.leftString(5)
strBuilder1 = strBuilder0.replaceAll("-!RdD", "-!RdDM ~/pd}<")
strBuilder2 = strBuilder1.append("-!RdD")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.deleteAll("-!RdDM ~/pd}<")

# Test 391
# --- translated method: test391 ---
strBuilder0 = StrBuilder(0)
strMatcher0 = StrMatcher.commaMatcher()
charArray0 = new char[7]
charArray0[0] = '0'
charArray0[1] = '0'
charArray0[2] = '0'
charArray0[3] = '0'
charArray0[4] = '0'
charArray0[5] = '0'
charArray0[6] = '0'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder1 = strBuilder0.deleteFirst('0')
strBuilder2 = StrBuilder('0')
strBuilder3 = strBuilder1.appendNewLine()
int0 = strBuilder1.lastIndexOf(strMatcher0, 0)
int1 = strBuilder1.indexOf(strMatcher0, (-1))
strBuilder4 = StrBuilder("eE$5zh>qo;B_W,uP#")
strBuilder5 = strBuilder3.appendFixedWidthPadLeft(JObject(strBuilder4, JClass("java.lang.Object")), 117, 's')
strTokenizer0 = StrTokenizer.getTSVInstance()
strBuilder6 = strBuilder0.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), JObject(None, JClass("java.lang.String")))
strBuilder7 = strBuilder4.deleteFirst("0lFxFNz)")
strBuilder8 = strBuilder1.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "v/G(ex(Yt")
strBuilder9 = strBuilder3.replaceAll(strMatcher1, JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder7.replace(strMatcher1, JObject(None, JClass("java.lang.String")), (-1), 1792, 3336)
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

# Test 9249
# --- translated method: test9249 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder((-4910))
strBuilder2 = strBuilder1.appendNewLine()
strBuilder3 = strBuilder2.deleteFirst("")
strBuilder4 = strBuilder2.replaceAll("length must be valid", "")
strBuilder5 = strBuilder1.appendFixedWidthPadRight(10, 10, 'C')
strBuilder6 = strBuilder2.ensureCapacity((-4532))
int0 = strBuilder6.indexOf("", (-4532))
strBuilder7 = StrBuilder()
strBuilder8 = strBuilder7.deleteFirst(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")))
int1 = strBuilder2.indexOf("Invalid offset: ", 246)
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strBuilder_StrBuilderWriter0.close()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder8.replace(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), "", 30, 0, 30)
} catch(Throwable t) {
verifyOracleException(t)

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

# Test 6010
# --- translated method: test6010 ---
strBuilder0 = StrBuilder(1866)
strBuilder1 = strBuilder0.deleteFirst("")
strBuilder2 = strBuilder1.replaceAll("", "")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder4.appendFixedWidthPadLeft(2766, (-4233), 'j')
strBuilder6 = StrBuilder((-4233))
boolean0 = strBuilder6.contains('k')
strBuilder_StrBuilderWriter1 = strBuilder5.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write("")
int0 = strBuilder6.indexOf("", 2766)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder5.append(">w4i`#Y", (-265), (-265))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6476
# --- translated method: test6476 ---
strBuilder0 = StrBuilder(1866)
strBuilder1 = strBuilder0.deleteFirst("")
strBuilder2 = strBuilder1.replaceAll("", "")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder4.appendFixedWidthPadLeft(2766, (-4233), 'j')
strBuilder6 = StrBuilder((-4233))
strBuilder_StrBuilderWriter1 = strBuilder5.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write("")
int0 = strBuilder6.indexOf("", 2766)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder5.append(">w4i`#Y", (-265), (-265))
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

# Test 6569
# --- translated method: test6569 ---
strBuilder0 = StrBuilder("#H Y>@Ok;j8GQQ9")
strBuilder1 = strBuilder0.replaceAll("2X`#}o5JuoOFr_np9", "./f:bt|D:")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder2 = StrBuilder(301)
strBuilder_StrBuilderReader0 = strBuilder2.StrBuilderReader()
strBuilder3 = strBuilder1.setCharAt(3, 'a')
strBuilder_StrBuilderReader0.reset()
strBuilder_StrBuilderReader0.reset()
strBuilder4 = strBuilder1.replaceFirst("#H Y>@Ok;j8GQQ9", "Invalid offset: ")
strBuilder_StrBuilderReader0.reset()
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder5.append(strBuilder1)
string0 = strBuilder0.rightString(1421)
charArray0 = strBuilder1.toCharArray()
int0 = strBuilder0.indexOf("")
strBuilder7 = StrBuilder()
int1 = strBuilder1.indexOf("j0U)b=l>du$z@@", 0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder7.toCharArray((-1), 0)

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

# Test 8961
# --- translated method: test8961 ---
strBuilder0 = StrBuilder("user.language")
strBuilder1 = strBuilder0.ensureCapacity(2401)
strBuilder2 = strBuilder0.append(2401)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strMatcher_StringMatcher0 = StringMatcher("")
strBuilder3 = strBuilder1.setNullText("[Defects4J_BugReport_Violation]")
strBuilder4 = StrBuilder()
strBuilder_StrBuilderTokenizer1 = strBuilder2.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer1.cloneReset()
strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 2401, '(')
strBuilder6 = strBuilder1.replaceAll("user.language", "[Defects4J_BugReport_Violation]")
strBuilder7 = strBuilder0.replaceAll(JObject(None, JClass("java.lang.String")), ":T,$")
strBuilder8 = strBuilder2.replaceFirst("XsJX7w RkLDM=K", JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderReader0 = strBuilder1.StrBuilderReader()
strBuilder_StrBuilderReader0.mark(1721)
stringBuffer0 = StringBuffer()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder7.append(stringBuffer0, 1721, 32)
} catch(Throwable t) {
verifyOracleException(t)

# Test 158
# --- translated method: test158 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendPadding(115, 'Y')
string0 = strBuilder1.rightString(1689)
strBuilder2 = strBuilder0.appendPadding(115, 'Y')
reader0 = strBuilder2.asReader()
strBuilder3 = strBuilder0.setLength(115)
strBuilder4 = strBuilder0.replaceAll("6!-YZ`", "m5xZi#(gQhoh)")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2530
strBuilder2.insert(2530, "6!-YZ`")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9041
# --- translated method: test9041 ---
strBuilder0 = StrBuilder("user.home")
strBuilder1 = strBuilder0.append("user.home")
strBuilder2 = strBuilder0.deleteFirst('V')
strMatcher_NoMatcher0 = NoMatcher()
strBuilder3 = strBuilder1.replaceAll(JObject(strMatcher_NoMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "user.home")
strBuilder4 = strBuilder2.insert(0, "user.home")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder5 = strBuilder2.append(JDouble('V'))
strBuilder_StrBuilderWriter0.write("P")
boolean0 = strBuilder2.contains(JObject(strMatcher_NoMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "user.home")
strBuilder7 = StrBuilder((-2325))
charArray0 = strBuilder7.toCharArray()
strBuilder8 = strBuilder0.append('V')
strBuilder9 = strBuilder4.appendNewLine()
strBuilder10 = strBuilder9.reverse()
strBuilder11 = strBuilder7.deleteFirst("Invalid offset: ")
string0 = strBuilder2.getNullText()
int0 = strBuilder11.hashCode()
strBuilder12 = StrBuilder(0)
strBuilder13 = strBuilder7.insert(0, JFloat(867.368))
boolean1 = strBuilder11.contains("")
int1 = 301
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder3.substring(1518, 301)
} catch(Throwable t) {
verifyOracleException(t)

# Test 8118
# --- translated method: test8118 ---
strBuilder0 = StrBuilder("user.home")
strBuilder1 = strBuilder0.append("user.home")
char0 = 'V'
strBuilder2 = strBuilder0.deleteFirst('V')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder1.replaceAll(strMatcher0, "user.home")
strBuilder4 = strBuilder2.insert(0, "user.home")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder5 = strBuilder2.append(JDouble('V'))
strBuilder_StrBuilderWriter0.write("P")
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "user.home")
strBuilder7 = StrBuilder((-2325))
charArray0 = strBuilder7.toCharArray()
strBuilder8 = strBuilder0.append('V')
strBuilder9 = strBuilder4.appendNewLine()
strBuilder10 = strBuilder9.reverse()
strBuilder11 = strBuilder7.deleteFirst("Invalid offset: ")
string0 = strBuilder2.getNullText()
int0 = strBuilder11.hashCode()
strBuilder12 = StrBuilder(0)
strBuilder13 = strBuilder7.insert(0, JFloat(867.368))
boolean1 = strBuilder11.contains("")
int1 = 301
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder3.substring(1518, 301)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6569
# --- translated method: test6569_dup1 ---
strBuilder0 = StrBuilder("user.home")
strBuilder1 = strBuilder0.append("user.home")
strBuilder2 = strBuilder0.deleteFirst('V')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder1.replaceAll(strMatcher0, "user.home")
strBuilder4 = strBuilder2.insert(0, "user.home")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder5 = strBuilder2.append(JDouble('V'))
strBuilder_StrBuilderWriter0.write("P")
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "user.home")
strBuilder7 = StrBuilder((-2325))
charArray0 = strBuilder7.toCharArray()
strBuilder8 = strBuilder0.append('V')
strBuilder9 = strBuilder4.appendNewLine()
strBuilder10 = strBuilder9.reverse()
strBuilder11 = strBuilder7.deleteFirst("Invalid offset: ")
string0 = strBuilder2.getNullText()
int0 = strBuilder11.hashCode()
strBuilder12 = StrBuilder(0)
strBuilder13 = strBuilder7.insert(0, JFloat(867.368))
boolean1 = strBuilder11.contains("")
int1 = 301
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder3.substring(1518, 301)
} catch(Throwable t) {
verifyOracleException(t)

# Test 8816
# --- translated method: test8816 ---
strBuilder0 = StrBuilder("user.home")
strBuilder1 = strBuilder0.append("user.home")
strMatcher0 = StrMatcher.noneMatcher()
strBuilder2 = strBuilder1.replaceAll(strMatcher0, "user.home")
strBuilder3 = strBuilder1.insert(0, "user.home")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder4 = strBuilder1.append(JDouble('V'))
strBuilder_StrBuilderWriter0.write("P")
boolean0 = strBuilder1.contains(strMatcher0)
strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "user.home")
strBuilder6 = StrBuilder((-2325))
charArray0 = strBuilder6.toCharArray()
strBuilder7 = strBuilder0.append('V')
strBuilder8 = strBuilder3.appendNewLine()
strBuilder9 = strBuilder8.reverse()
strBuilder10 = strBuilder6.deleteFirst("Invalid offset: ")
string0 = strBuilder0.getNullText()
int0 = strBuilder10.hashCode()
strBuilder11 = StrBuilder(0)
strBuilder12 = strBuilder6.insert(0, JFloat(867.368))
boolean1 = strBuilder10.contains("")
int1 = 301
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder2.substring(1518, 301)
} catch(Throwable t) {
verifyOracleException(t)

# Test 9799
# --- translated method: test9799 ---
strBuilder0 = StrBuilder("user.home")
strBuilder1 = strBuilder0.append("user.home")
strBuilder2 = strBuilder0.deleteFirst('V')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder1.replaceAll(strMatcher0, "user.home")
strBuilder4 = strBuilder2.insert(0, "user.home")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder5 = strBuilder2.append(JDouble('V'))
strBuilder_StrBuilderWriter0.write("pP")
int0 = strBuilder3.indexOf(strMatcher0, 0)
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "user.home")
strBuilder7 = StrBuilder((-2325))
charArray0 = strBuilder7.toCharArray()
writer0 = strBuilder7.asWriter()
strBuilder8 = strBuilder0.append('V')
strBuilder9 = strBuilder4.appendNewLine()
strBuilder10 = strBuilder9.reverse()
strBuilder11 = strBuilder7.deleteFirst("Invalid offset: ")
string0 = strBuilder2.getNullText()
int1 = StrBuilder.CAPACITY
strBuilder12 = StrBuilder(0)
strBuilder13 = strBuilder7.insert(0, JFloat(867.368))
boolean1 = strBuilder11.contains("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder3.substring(1518, 301)
} catch(Throwable t) {
verifyOracleException(t)

# Test 10398
# --- translated method: test10398 ---
strBuilder0 = StrBuilder("user.home")
strBuilder1 = strBuilder0.append("user.home")
strMatcher0 = StrMatcher.noneMatcher()
strBuilder2 = strBuilder1.replaceAll(strMatcher0, "user.home")
strBuilder3 = strBuilder1.insert(0, "user.home")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write("P")
boolean0 = strBuilder1.contains(strMatcher0)
strBuilder4 = strBuilder0.replaceAll("Invalid offset: ", "user.home")
strBuilder5 = StrBuilder((-2325))
charArray0 = strBuilder5.toCharArray()
strBuilder6 = strBuilder5.append(strBuilder3)
strBuilder7 = strBuilder0.append('V')
strBuilder8 = strBuilder3.appendNewLine()
strBuilder9 = strBuilder8.reverse()
strBuilder10 = strBuilder5.deleteFirst("Invalid offset: ")
strBuilder11 = strBuilder3.deleteFirst("P")
string0 = strBuilder3.getNullText()
int0 = strBuilder8.hashCode()
stringBuffer0 = StringBuffer()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# length must be valid
strBuilder1.append(stringBuffer0, 0, 1833)
} catch(Throwable t) {
verifyOracleException(t)

# Test 9072
# --- translated method: test9072 ---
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
boolean1 = strBuilder1.contains("awt.toolkit")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder5.substring(301, (-181))
} catch(Throwable t) {
verifyOracleException(t)

# Test 9526
# --- translated method: test9526 ---
strBuilder0 = StrBuilder("user.home")
strBuilder1 = strBuilder0.append("user.home")
char0 = 'V'
strMatcher0 = StrMatcher.noneMatcher()
strBuilder2 = strBuilder1.replaceAll(strMatcher0, "user.home")
strBuilder3 = strBuilder0.insert(0, "user.home")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder4 = strBuilder0.append(JDouble('V'))
strBuilder_StrBuilderWriter0.write("user.home")
boolean0 = strBuilder1.contains(strMatcher0)
strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "user.home")
strBuilder6 = StrBuilder((-2325))
charArray0 = strBuilder6.toCharArray()
strBuilder7 = strBuilder0.append('V')
strBuilder8 = strBuilder3.appendNewLine()
strBuilder9 = strBuilder8.reverse()
strBuilder10 = strBuilder6.deleteFirst("Invalid offset: ")
string0 = strBuilder0.getNullText()
strBuilder11 = StrBuilder()
strBuilder12 = strBuilder6.insert(0, JFloat(867.368))
boolean1 = strBuilder10.contains("")
int0 = 301
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder2.substring(1518, 301)
} catch(Throwable t) {
verifyOracleException(t)

# Test 8960
# --- translated method: test8960 ---
strBuilder0 = StrBuilder("9AWqAamdx")
strMatcher0 = StrMatcher.doubleQuoteMatcher()
boolean0 = strBuilder0.contains(strMatcher0)
string0 = "Invalid offset: "
strBuilder1 = strBuilder0.replaceAll("end < start", "I ]%QUkVo")
int0 = 2297
strBuilder2 = StrBuilder(2297)
charArray0 = strBuilder2.toCharArray()
strBuilder3 = StrBuilder("end < start")
strBuilder4 = strBuilder3.append('>')
strBuilder5 = strBuilder0.appendNewLine()
strBuilder6 = strBuilder0.reverse()
strBuilder7 = strBuilder5.deleteFirst("Invalid offset: ")
string1 = strBuilder6.getNullText()
strBuilder8 = strBuilder4.deleteAll_original("I ]%QUkVo")
strBuilder9 = StrBuilder(393)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -653
strBuilder0.insert((-653), JFloat(393))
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

# Test 4478
# --- translated method: test4478 ---
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("awt.toolkit")
strBuilder2 = strBuilder0.deleteFirst('L')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder2.insert(0, "awt.toolkit")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write(0)
strBuilder4 = strBuilder2.append(0.0)
strBuilder_StrBuilderWriter0.write("")
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit")
strBuilder6 = StrBuilder("Invalid offset: ")
charArray0 = strBuilder6.toCharArray()
strBuilder7 = strBuilder0.append('L')
strBuilder8 = strBuilder6.minimizeCapacity()
strBuilder9 = strBuilder3.appendNewLine()
strBuilder10 = StrBuilder()
strBuilder11 = strBuilder6.deleteFirst("Invalid offset: ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 76
strBuilder5.insert(JInt('L'), JFloat(0.0))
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

# Test 1663
# --- translated method: test1663 ---
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("awt.toolkit")
strBuilder2 = strBuilder1.replaceAll("WI5>O&d5t&|uBpQzLJt", "")
strBuilder3 = StrBuilder((-1889))
string0 = strBuilder2.getNullText()
int0 = strBuilder0.hashCode()
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder4.appendNewLine()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 194
strBuilder5.insert(194, JFloat(0.0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 80
# --- translated method: test80 ---
strBuilder0 = StrBuilder("1.2")
strBuilder1 = strBuilder0.clear()
string0 = strBuilder1.midString(3, 1365)
strBuilder2 = StrBuilder(JObject(None, JClass("java.lang.String")))
strBuilder3 = strBuilder0.append(strBuilder2)
charArray0 = new char[6]
charArray0[0] = '{'
charArray0[1] = 'N'
charArray1 = new char[2]
charArray1[0] = 'N'
charArray1[1] = '{'
strBuilder4 = strBuilder3.append(charArray1)
charArray0[2] = '<'
charArray0[3] = 'n'
charArray0[4] = '4'
charArray0[5] = '|'
strBuilder5 = strBuilder3.append(charArray0)
strBuilder6 = strBuilder5.replaceAll_original("1.2", "")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2765
strBuilder4.insert(2765, (JLong(-1860)))
} catch(Throwable t) {
verifyOracleException(t)

# Test 54
# --- translated method: test54 ---
string0 = "awt.toolkit"
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("awt.toolkit")
strBuilder2 = strBuilder0.deleteFirst('V')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder1.replaceAll(strMatcher0, "awt.toolkit")
strBuilder4 = strBuilder2.insert(0, "awt.toolkit")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write(0)
strBuilder5 = strBuilder2.append(0.0)
string1 = ""
strBuilder_StrBuilderWriter0.write("")
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2325
strBuilder1.charAt((-2325))
} catch(Throwable t) {
verifyOracleException(t)

# Test 34
# --- translated method: test34 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst("_6MU")
int0 = (-747)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -747
strBuilder0.deleteCharAt((-747))
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.clear()
string0 = "F=%~x{j0}}Z"
strBuilder2 = strBuilder1.append(True)
charArray0 = new char[2]
charArray0[0] = '\''
charArray0[1] = '!'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder3 = strBuilder2.deleteFirst("F=%~x{j0}}Z")
int0 = strBuilder2.lastIndexOf(strMatcher0, 3013)
int1 = 715
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 715
strBuilder2.insert(715, True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 54
# --- translated method: test54 ---
string0 = "awt.toolkit"
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("awt.toolkit")
strBuilder2 = strBuilder0.deleteFirst('V')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder1.replaceAll(strMatcher0, "awt.toolkit")
strBuilder4 = strBuilder2.insert(0, "awt.toolkit")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write(0)
strBuilder5 = strBuilder2.append(0.0)
string1 = ""
strBuilder_StrBuilderWriter0.write("")
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2325
strBuilder1.charAt((-2325))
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

# Test 4099
# --- translated method: test4099 ---
string0 = "AIX"
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.replaceAll("", "AIX")
strTokenizer0 = StrTokenizer.getTSVInstance((char[]) None)
strBuilder2 = strBuilder0.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "")
strBuilder3 = strBuilder0.append("pLOi^3^1~g?:r")
strBuilder4 = strBuilder0.append("1k")
int0 = strBuilder2.indexOf("1k")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2956
strBuilder4.insert((-2956), (char[]) None)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2994
# --- translated method: test2994 ---
strBuilder0 = StrBuilder("4.0")
int0 = 42
strBuilder1 = strBuilder0.appendFixedWidthPadRight(42, 45, 'R')
strBuilder2 = StrBuilder()
string0 = None
strBuilder3 = strBuilder2.deleteAll_original(JObject(None, JClass("java.lang.String")))
strBuilder4 = StrBuilder((-1860))
string1 = "`"
strBuilder5 = strBuilder1.replaceAll("`", JObject(None, JClass("java.lang.String")))
strBuilder6 = StrBuilder((-295))
strBuilder7 = strBuilder6.trim()
writer0 = strBuilder5.asWriter()
charArray0 = new char[0]
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 101
strBuilder3.insert(101, charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2328
# --- translated method: test2328 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrMatcher")
strBuilder1 = strBuilder0.replaceAll("org.apache.commons.lang.text.StrMatcher", "org.apache.commons.lang.text.StrMatcher")
strBuilder_StrBuilderReader0 = strBuilder1.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2509
strBuilder1.insert(2509, 'k')
} catch(Throwable t) {
verifyOracleException(t)

# Test 741
# --- translated method: test741 ---
strBuilder0 = StrBuilder()
strMatcher0 = StrMatcher.spaceMatcher()
string0 = ""
strMatcher1 = StrMatcher.stringMatcher("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(34, 34, '9')
strBuilder2 = strBuilder1.deleteAll_original("")
strBuilder3 = strBuilder2.append('9')
strBuilder4 = strBuilder2.replaceAll("os.version", "")
strBuilder5 = strBuilder4.trim()
writer0 = strBuilder1.asWriter()
char0 = strBuilder0.charAt(34)
int0 = 572
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 572
strBuilder0.insert(572, "HBc-P")
} catch(Throwable t) {
verifyOracleException(t)

# Test 522
# --- translated method: test522 ---
strBuilder0 = StrBuilder("SeO<;gZ{A8aw28\"xw")
charArray0 = new char[5]
strBuilder1 = strBuilder0.append((JFloat(-1.0)))
strBuilder1.validateIndex(15)
strBuilder2 = StrBuilder(JObject(None, JClass("java.lang.String")))
int0 = strBuilder2.indexOf(JObject(None, JClass("java.lang.String")))
strBuilder3 = StrBuilder("v9<>v3DF'&T.Mtp7Ef")
int1 = (-667)
strBuilder4 = StrBuilder((-1))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder4.append(strBuilder0, (-667), 14)
} catch(Throwable t) {
verifyOracleException(t)

# Test 68
# --- translated method: test68 ---
strBuilder0 = StrBuilder("java.specification.version")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(object0, 0, '!')
strBuilder2 = strBuilder0.append(JFloat(1.0))
strBuilder2.validateIndex(0)
int0 = strBuilder1.indexOf("*8]Qeb[6/>69?g|;:p")
charArray0 = new char[5]
charArray0[0] = '!'
charArray0[1] = '!'
charArray0[2] = '!'
charArray0[3] = '!'
charArray0[4] = '!'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 273
strBuilder2.insert(273, charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 46
# --- translated method: test46 ---
string0 = "l[3N6%n\"1X(#Hf"
strBuilder0 = new StrBuilder("l[3N6%n\"1X(#Hf")
strBuilder1 = strBuilder0.append("l[3N6%n\"1X(#Hf")
strBuilder2 = strBuilder1.replaceAll_original("", "</KdjIP")
boolean0 = strBuilder0.contains("")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder3 = strBuilder0.setNullText("l[3N6%n\"1X(#Hf")
strMatcher0 = StrMatcher.singleQuoteMatcher()
int0 = strBuilder3.indexOf(strMatcher0, (-1646))
strMatcher_StringMatcher0 = StringMatcher("")
strBuilder4 = strBuilder3.replaceFirst(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1646
strBuilder4.charAt((-1646))
} catch(Throwable t) {
verifyOracleException(t)

# Test 26
# --- translated method: test26 ---
strBuilder0 = StrBuilder()
string0 = "'(`d"
strBuilder1 = strBuilder0.replaceAll("'(`d", "AIX")
strTokenizer0 = StrTokenizer.getTSVInstance((char[]) None)
strBuilder2 = strBuilder1.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "@RZ1:Eiw=K&\"eC ")
int0 = strBuilder0.lastIndexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), (-2626))
char0 = 'u'
strBuilder3 = strBuilder0.appendFixedWidthPadLeft(JObject(strBuilder1, JClass("java.lang.Object")), 116, '\"')
boolean0 = strBuilder0.contains('u')
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -633
strBuilder0.validateRange((-633), (-2626))
} catch(Throwable t) {
verifyOracleException(t)

# Test 26
# --- translated method: test26 ---
strBuilder0 = StrBuilder()
string0 = "'(`d"
strBuilder1 = strBuilder0.replaceAll("'(`d", "AIX")
strTokenizer0 = StrTokenizer.getTSVInstance((char[]) None)
strBuilder2 = strBuilder1.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "@RZ1:Eiw=K&\"eC ")
int0 = strBuilder0.lastIndexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), (-2626))
char0 = 'u'
strBuilder3 = strBuilder0.appendFixedWidthPadLeft(JObject(strBuilder1, JClass("java.lang.Object")), 116, '\"')
boolean0 = strBuilder0.contains('u')
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -633
strBuilder0.validateRange((-633), (-2626))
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

# Test 1258
# --- translated method: test1258 ---
strBuilder0 = StrBuilder("java.specification.name")
strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name")
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(strBuilder0, JClass("java.lang.Object"))
objectArray0[1] = JObject(strBuilder0, JClass("java.lang.Object"))
objectArray0[2] = JObject("java.specification.name", JClass("java.lang.Object"))
strBuilder2 = StrBuilder("java.specification.name")
strBuilder3 = strBuilder2.appendWithSeparators(objectArray0, "")
strBuilder4 = strBuilder1.appendWithSeparators(objectArray0, "{cF~V-w&`4x_")
strBuilder5 = strBuilder3.replaceAll_original("java.specification.name", "F/:)?/L(+")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2667
strBuilder2.deleteCharAt(2667)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1163
# --- translated method: test1163 ---
strBuilder0 = StrBuilder("user.timezone")
strBuilder1 = strBuilder0.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
int0 = 0
strBuilder2 = strBuilder1.insert(0, "/nd)Ppf.%0W^'X~u")
int1 = 2021
strBuilder3 = strBuilder0.appendFixedWidthPadLeft(JObject("user.timezone", JClass("java.lang.Object")), 2021, 'Y')
strTokenizer0 = strBuilder0.asTokenizer()
int2 = strBuilder1.indexOf("0I[aA:PT")
strBuilder4 = StrBuilder((-290))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
long0 = strBuilder_StrBuilderReader0.skip(JLong(44))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 57
strBuilder4.insert(57, JLong(44))
} catch(Throwable t) {
verifyOracleException(t)

# Test 883
# --- translated method: test883 ---
strBuilder0 = StrBuilder("java.specification.name")
strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name")
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(strBuilder0, JClass("java.lang.Object"))
objectArray0[1] = JObject(strBuilder0, JClass("java.lang.Object"))
objectArray0[2] = JObject("java.specification.name", JClass("java.lang.Object"))
objectArray0[3] = JObject(strBuilder1, JClass("java.lang.Object"))
objectArray0[4] = JObject(strBuilder0, JClass("java.lang.Object"))
strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, "java.specification.name")
strBuilder3 = strBuilder0.replaceAll_original("org.apache.commons.lang.text.StrBuilder", "org.apache.commons.lang.text.StrBuilder")
strBuilder4 = strBuilder1.deleteCharAt(21)
strBuilder5 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrBuilder", "Windows")
strBuilder6 = StrBuilder("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder6.substring(2667, 2667)
} catch(Throwable t) {
verifyOracleException(t)

# Test 631
# --- translated method: test631 ---
strBuilder0 = StrBuilder()
int0 = 4173
strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 4173, 'y')
boolean0 = strBuilder0.startsWith("1.3")
stringBuffer0 = strBuilder0.toStringBuffer()
strMatcher0 = StrMatcher.stringMatcher("1.3")
strBuilder2 = strBuilder0.replaceAll(strMatcher0, "1.3")
strBuilder3 = strBuilder1.deleteCharAt(48)
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
strBuilder_StrBuilderWriter1.flush()
strBuilder4 = strBuilder2.deleteFirst("1.3")
string0 = "~)<gmznV"
strBuilder5 = strBuilder0.replaceAll_original("~)<gmznV", "1.3")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder3.toCharArray(4173, 1164)
} catch(Throwable t) {
verifyOracleException(t)

# Test 22
# --- translated method: test22 ---
strBuilder0 = StrBuilder("java.specification.name")
int0 = 108
strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name")
charArray0 = new char[6]
charArray0[0] = '`'
charArray0[1] = 'Q'
charArray0[2] = ']'
charArray0[3] = 'Y'
charArray0[4] = 'o'
charArray0[5] = '/'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 5070
strBuilder1.getChars(108, 5070, charArray0, 108)
} catch(Throwable t) {
verifyOracleException(t)

# Test 883
# --- translated method: test883 ---
strBuilder0 = StrBuilder("java.specification.name")
strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name")
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(strBuilder0, JClass("java.lang.Object"))
objectArray0[1] = JObject(strBuilder0, JClass("java.lang.Object"))
objectArray0[2] = JObject("java.specification.name", JClass("java.lang.Object"))
objectArray0[3] = JObject(strBuilder1, JClass("java.lang.Object"))
objectArray0[4] = JObject(strBuilder0, JClass("java.lang.Object"))
strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, "java.specification.name")
strBuilder3 = strBuilder0.replaceAll_original("org.apache.commons.lang.text.StrBuilder", "org.apache.commons.lang.text.StrBuilder")
strBuilder4 = strBuilder1.deleteCharAt(21)
strBuilder5 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrBuilder", "Windows")
strBuilder6 = StrBuilder("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder6.substring(2667, 2667)
} catch(Throwable t) {
verifyOracleException(t)

# Test 631
# --- translated method: test631 ---
strBuilder0 = StrBuilder()
int0 = 4173
strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 4173, 'y')
boolean0 = strBuilder0.startsWith("1.3")
stringBuffer0 = strBuilder0.toStringBuffer()
strMatcher0 = StrMatcher.stringMatcher("1.3")
strBuilder2 = strBuilder0.replaceAll(strMatcher0, "1.3")
strBuilder3 = strBuilder1.deleteCharAt(48)
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
strBuilder_StrBuilderWriter1.flush()
strBuilder4 = strBuilder2.deleteFirst("1.3")
string0 = "~)<gmznV"
strBuilder5 = strBuilder0.replaceAll_original("~)<gmznV", "1.3")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder3.toCharArray(4173, 1164)
} catch(Throwable t) {
verifyOracleException(t)

# Test 22
# --- translated method: test22_dup1 ---
strBuilder0 = StrBuilder("java.specification.name")
int0 = 108
strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name")
charArray0 = new char[6]
charArray0[0] = '`'
charArray0[1] = 'Q'
charArray0[2] = ']'
charArray0[3] = 'Y'
charArray0[4] = 'o'
charArray0[5] = '/'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 5070
strBuilder1.getChars(108, 5070, charArray0, 108)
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

# Test 8276
# --- translated method: test8276 ---
string0 = "$"
strBuilder0 = StrBuilder("$")
strBuilder1 = strBuilder0.replaceAll("$", "$")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 116
strBuilder1.deleteCharAt(116)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1269
# --- translated method: test1269 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = strBuilder0.append(2587)
strBuilder2 = strBuilder0.replaceAll("java.awt.fonts", "HBWYtPtk]y")
reader0 = strBuilder1.asReader()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2472
strBuilder2.insert(2472, JObject(strBuilder0, JClass("java.lang.Object")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 478
# --- translated method: test478 ---
strBuilder0 = StrBuilder("java.awt.fonts")
int0 = 47
strBuilder1 = strBuilder0.append(47)
strBuilder2 = strBuilder0.clear()
strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
strBuilder4 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1867
strBuilder4.insert((-1867), JObject(None, JClass("java.lang.Object")))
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

# Test 2199
# --- translated method: test2199 ---
strBuilder0 = StrBuilder("Y")
strMatcher0 = StrMatcher.doubleQuoteMatcher()
strBuilder1 = strBuilder0.append('D')
int0 = 52
strBuilder2 = strBuilder0.setLength(52)
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.deleteFirst("Y")
strBuilder5 = strBuilder2.minimizeCapacity()
charArray0 = new char[1]
charArray0[0] = 'D'
strBuilder3.buffer = charArray0
strMatcher1 = StrMatcher.stringMatcher("")
int1 = strBuilder3.indexOf(strMatcher0, 29)
stringBuffer0 = StringBuffer()
strMatcher2 = StrMatcher.noneMatcher()
strBuilder6 = StrBuilder()
int2 = strBuilder6.lastIndexOf(strMatcher1)
strBuilder7 = strBuilder0.replaceAll("ys", "Y")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder7.substring(52)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1597
# --- translated method: test1597 ---
strBuilder0 = StrBuilder("Y")
strMatcher0 = StrMatcher.doubleQuoteMatcher()
strBuilder1 = strBuilder0.append('D')
strBuilder2 = strBuilder0.setLength(52)
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.deleteFirst("Y")
strBuilder5 = strBuilder2.minimizeCapacity()
charArray0 = new char[1]
charArray0[0] = 'D'
strBuilder3.buffer = charArray0
strMatcher1 = StrMatcher.stringMatcher("")
int0 = strBuilder3.indexOf(strMatcher0, 29)
stringBuffer0 = StringBuffer()
strMatcher2 = StrMatcher.noneMatcher()
strBuilder6 = StrBuilder()
int1 = strBuilder6.lastIndexOf(strMatcher1)
strBuilder7 = strBuilder0.replaceAll("ys", "Y")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder7.substring(52)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5359
# --- translated method: test5359 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
int0 = strBuilder0.indexOf("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder1 = strBuilder0.replaceAll("Invalid length: ", "mPDBKYz75rj2dUN")
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll("$.#<%jgZpf5_[3oZSP")
strMatcher0 = StrMatcher.spaceMatcher()
int1 = 554
strBuilder4 = strBuilder1.replace(strMatcher0, "Z/8 Jl7$:S u", 0, 17, 114)
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder5 = strBuilder1.appendFixedWidthPadLeft((-1), 0, '?')
strBuilder6 = StrBuilder("Z/8 Jl7$:S u")
strBuilder_StrBuilderWriter1 = strBuilder6.StrBuilderWriter()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer", 114, 554)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1327
# --- translated method: test1327 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = strBuilder1.deleteAll_original("(Fs")
strBuilder3 = strBuilder2.deleteAll('')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder4 = new StrBuilder("4cqUl8L+K?7#(4")
charArray0 = new char[5]
charArray0[0] = ''
charArray0[1] = 'L'
charArray0[2] = ''
charArray0[3] = ''
charArray0[4] = ''
strBuilder5 = strBuilder0.replaceAll("9.f{7S^lxEH0Bb", "9.f{7S^lxEH0Bb")
strMatcher0 = StrMatcher.charSetMatcher("")
int0 = strBuilder3.lastIndexOf(strMatcher0, 3633)
stringBuffer0 = strBuilder4.toStringBuffer()
int1 = strBuilder5.indexOf(strMatcher0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.replace(483, 3633, "hJ6fU")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1107
# --- translated method: test1107 ---
strBuilder0 = StrBuilder(0)
int0 = strBuilder0.indexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), (-1151))
strBuilder1 = strBuilder0.deleteFirst('H')
boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|")
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder2 = strBuilder0.replaceFirst('y', 'y')
strBuilder3 = strBuilder2.clear()
strBuilder4 = strBuilder3.append(False)
charArray0 = new char[0]
strBuilder5 = strBuilder1.insert(0, charArray0)
string0 = ""
strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "")
int1 = strBuilder6.lastIndexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), 3633)
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder7 = strBuilder1.append(JDouble(0))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
strBuilder7.toCharArray((-1151), (-1151))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1043
# --- translated method: test1043 ---
strBuilder0 = StrBuilder(0)
strMatcher_NoMatcher0 = NoMatcher()
int0 = 308
strBuilder1 = StrBuilder(0)
strBuilder2 = strBuilder1.deleteFirst(JObject(None, JClass("java.lang.String")))
strBuilder3 = strBuilder2.setLength(238)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = StrBuilder("/JFc+P4mv")
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder5.deleteAll("/JFc+P4mv")
strBuilder7 = StrBuilder(833)
string0 = strBuilder5.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher(" }]T")
string1 = "z3M5LRK}O~1I"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder6.replace(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), "z3M5LRK}O~1I", 20, 63, (-1649))

# Test 1107
# --- translated method: test1107 ---
strBuilder0 = StrBuilder(0)
int0 = strBuilder0.indexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), (-1151))
strBuilder1 = strBuilder0.deleteFirst('H')
boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|")
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder2 = strBuilder0.replaceFirst('y', 'y')
strBuilder3 = strBuilder2.clear()
strBuilder4 = strBuilder3.append(False)
charArray0 = new char[0]
strBuilder5 = strBuilder1.insert(0, charArray0)
string0 = ""
strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "")
int1 = strBuilder6.lastIndexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), 3633)
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder7 = strBuilder1.append(JDouble(0))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
strBuilder7.toCharArray((-1151), (-1151))
} catch(Throwable t) {
verifyOracleException(t)

# Test 49
# --- translated method: test49 ---
strBuilder0 = StrBuilder(0)
int0 = strBuilder0.indexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), (-1151))
strBuilder1 = strBuilder0.deleteFirst('H')
boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|")
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder2 = strBuilder0.replaceFirst('y', 'y')
strBuilder3 = strBuilder2.clear()
charArray0 = new char[0]
strBuilder4 = strBuilder1.insert(0, charArray0)
string0 = ""
strBuilder5 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "")
int1 = strBuilder5.lastIndexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), 3633)
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder6 = strBuilder1.append(JDouble(0))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
strBuilder6.toCharArray((-1151), (-1151))
} catch(Throwable t) {
verifyOracleException(t)

# Test 7251
# --- translated method: test7251 ---
strBuilder0 = StrBuilder()
strMatcher_NoMatcher0 = NoMatcher()
strMatcher0 = StrMatcher.charSetMatcher(JObject(None, JClass("java.lang.String")))
int0 = strBuilder0.indexOf(JObject(strMatcher_NoMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder1 = StrBuilder("4.1")
strBuilder2 = strBuilder0.replaceAll("4.1", "p|#0 Q.m$Z&%mb\"[08")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder3 = strBuilder1.deleteAll("p|#0 Q.m$Z&%mb\"[08")
strBuilder4 = strBuilder1.deleteFirst("4.1")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder4.substring(246)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3734
# --- translated method: test3734 ---
strBuilder0 = StrBuilder()
strMatcher_NoMatcher0 = NoMatcher()
int0 = strBuilder0.indexOf(JObject(strMatcher_NoMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder1 = StrBuilder("4.1")
strBuilder2 = strBuilder0.replaceAll("4.1", "p|#0 Q.m$Z&%mb\"[08")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder3 = strBuilder1.deleteAll("p|#0 Q.m$Z&%mb\"[08")
strBuilder4 = strBuilder1.deleteFirst("4.1")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder4.substring(246)
} catch(Throwable t) {
verifyOracleException(t)
