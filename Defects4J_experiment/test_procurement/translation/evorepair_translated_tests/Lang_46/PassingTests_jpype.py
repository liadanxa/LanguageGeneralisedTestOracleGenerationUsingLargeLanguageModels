# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_46\PassingTests.java

from java.io import File
from java.io import StringWriter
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
from org.apache.commons.lang import StringEscapeUtils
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

# Test 52
# --- translated method: test52 ---
string0 = "''"
string1 = StringEscapeUtils.unescapeJavaScript("''")
string2 = StringEscapeUtils.escapeJavaScript("''")
string3 = StringEscapeUtils.escapeXml("''")
stringWriter0 = StringWriter()
charArray0 = new char[0]
stringWriter0.write(charArray0)
stringWriter0.close()
stringWriter1 = stringWriter0.append('<')
string4 = ""
stringWriter1.flush()
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "")

# Test 40
# --- translated method: test40 ---
string0 = StringEscapeUtils.unescapeJava("")
stringWriter0 = StringWriter(0)
stringWriter0.close()
stringWriter0.flush()
StringEscapeUtils.escapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "")
string1 = "8482"
stringWriter0.write("", 0, 0)
StringEscapeUtils.escapeXml(JObject(stringWriter0, JClass("java.io.Writer")), "8482")
string2 = StringEscapeUtils.unescapeJavaScript("8482")
int0 = 148
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 148
stringWriter0.append(JObject("8482", JClass("CharSequence")), 0, 148)
} catch(Throwable t) {
verifyOracleException(t)

# Test 20
# --- translated method: test20 ---
string0 = "aelig"
string1 = StringEscapeUtils.escapeJava("aelig")

# Test 866
# --- translated method: test866 ---
stringEscapeUtils0 = StringEscapeUtils()
string0 = "mdash"
string1 = StringEscapeUtils.escapeJava("mdash")

# Test 52
# --- translated method: test52_dup1 ---
string0 = "\"My'Z'hv"
string1 = StringEscapeUtils.escapeJava_original("\"My'Z'hv")
string2 = "@`"
string3 = StringEscapeUtils.escapeJava("@`")

# Test 16
# --- translated method: test16 ---
string0 = StringEscapeUtils.escapeJavaScript("eg0>DUQ_")
stringWriter0 = StringWriter()
stringWriter0.write("KK")
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "eg0>DUQ_")

# Test 20
# --- translated method: test20_dup1 ---
stringWriter0 = StringWriter(44)
stringWriter0.write("")
StringEscapeUtils.unescapeXml(JObject(stringWriter0, JClass("java.io.Writer")), "MuQVMo~Mk")
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "MuQVMo~Mk")

# Test 3090
# --- translated method: test3090 ---
string0 = StringEscapeUtils.escapeJava("@`3KVNX")

# Test 2
# --- translated method: test2 ---
string0 = StringEscapeUtils.unescapeHtml(";_u>]q0gY$ED;LJ9a")
string1 = StringEscapeUtils.escapeJava("KVE%g]3G=yzg-#5$u%")

# Test 4469
# --- translated method: test4469 ---
string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\\\"0t\\/&k +14NP")
string3 = StringEscapeUtils.escapeJava("`\\\"0t\\/&k +14NP")

# Test 478
# --- translated method: test478 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('T')
string0 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
StringEscapeUtils.escapeJava(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeSql("YdF#=Epy")
stringEscapeUtils0 = StringEscapeUtils()
string2 = StringEscapeUtils.unescapeHtml("")
string3 = "\\u0"
string4 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
string5 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
string6 = StringEscapeUtils.unescapeXml(string3)
stringWriter2 = StringWriter(13)
StringEscapeUtils.escapeJava(JObject(stringWriter2, JClass("java.io.Writer")), "")
string7 = StringEscapeUtils.escapeJava("[r?yl")

# Test 8
# --- translated method: test8 ---
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJava("GD%<~MS_`a*(}b{@oW")

# Test 20872
# --- translated method: test20872 ---
string0 = ""
string1 = StringEscapeUtils.escapeJava("")
string2 = StringEscapeUtils.escapeJava("org.apache.commons.lang.StringEscapeUtils")

# Test 867
# --- translated method: test867 ---
string0 = StringEscapeUtils.escapeJava("8k*'F4IdqWm-s")

# Test 76
# --- translated method: test76_dup1 ---
string0 = StringEscapeUtils.escapeJava_original(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeHtml("uwjUe?`0.$2Jg,v")
string2 = StringEscapeUtils.escapeSql(JObject(None, JClass("java.lang.String")))
string3 = StringEscapeUtils.escapeSql(JObject(None, JClass("java.lang.String")))
string4 = None
string5 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 8
# --- translated method: test8_dup1 ---
stringWriter0 = StringWriter(92)
string0 = ""
string1 = StringEscapeUtils.escapeJava("")

# Test 644
# --- translated method: test644 ---
string0 = StringEscapeUtils.escapeJavaScript("Khd4um @5Ab6|$")
string1 = StringEscapeUtils.unescapeHtml("Khd4um @5Ab6|$")
string2 = StringEscapeUtils.unescapeJavaScript("")
string3 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 24
# --- translated method: test24 ---
string0 = StringEscapeUtils.escapeHtml("")
string1 = StringEscapeUtils.escapeCsv("")
string2 = StringEscapeUtils.unescapeJava("")
string3 = StringEscapeUtils.escapeJavaScript("")
string4 = "\\P&C"
string5 = StringEscapeUtils.unescapeHtml("P&C")
string6 = StringEscapeUtils.unescapeJavaScript("")
string7 = StringEscapeUtils.unescapeJavaScript("P&C")
stringWriter0 = StringWriter(146)
charArray0 = new char[3]
charArray0[0] = '}'
charArray0[1] = '='
charArray0[2] = '@'
stringWriter0.write(charArray0)
string8 = ""
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 146
stringWriter0.append(JObject("P&C", JClass("CharSequence")), 146, 146)

# Test 12
# --- translated method: test12 ---
string0 = StringEscapeUtils.escapeJava("sup2")

# Test 8
# --- translated method: test8_dup2 ---
string0 = StringEscapeUtils.escapeJava("")

# Test 17876
# --- translated method: test17876 ---
string0 = StringEscapeUtils.escapeJava("&ckgG#0pXXzf9[ux")

# Test 66
# --- translated method: test66 ---
string0 = ""
string1 = StringEscapeUtils.escapeXml("")
string2 = StringEscapeUtils.escapeJava_original("")
string3 = None
string4 = StringEscapeUtils.escapeJava_original(JObject(None, JClass("java.lang.String")))
string5 = StringEscapeUtils.escapeXml(JObject(None, JClass("java.lang.String")))
string6 = StringEscapeUtils.unescapeJavaScript("")
string7 = StringEscapeUtils.escapeXml("2^gZT7ciJ{@")
string8 = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.io.Writer")), "")
} catch(Throwable t) {
verifyOracleException(t)

# Test 34
# --- translated method: test34 ---
string0 = StringEscapeUtils.escapeJava_original("mP$^/KWV*")
string1 = StringEscapeUtils.unescapeCsv("")
stringWriter0 = StringWriter()
stringWriter0.write(7)
StringEscapeUtils.unescapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "")
stringWriter0.close()
stringWriter0.write(767)
StringEscapeUtils.escapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "")
stringWriter0.close()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -4807
stringWriter0.append(JObject("", JClass("CharSequence")), 0, (-4807))
} catch(Throwable t) {
verifyOracleException(t)

# Test 28
# --- translated method: test28 ---
string0 = "szlig"
string1 = StringEscapeUtils.escapeCsv("szlig")
string2 = "'|Hf6UFPW@|(\""
string3 = StringEscapeUtils.escapeJava("'|Hf6UFPW@|(\"")

# Test 28
# --- translated method: test28 ---
string0 = "szlig"
string1 = StringEscapeUtils.escapeCsv("szlig")
string2 = "'|Hf6UFPW@|(\""
string3 = StringEscapeUtils.escapeJava("'|Hf6UFPW@|(\"")

# Test 779
# --- translated method: test779 ---
string0 = StringEscapeUtils.escapeJava("deg")

# Test 44
# --- translated method: test44 ---
stringEscapeUtils0 = StringEscapeUtils()
stringWriter0 = StringWriter()
string0 = "org.apache.commons.lang.StringEscapeUtils"
string1 = StringEscapeUtils.escapeJava_original("org.apache.commons.lang.StringEscapeUtils")
stringWriter1 = stringWriter0.append(JObject("org.apache.commons.lang.StringEscapeUtils", JClass("CharSequence")))
charArray0 = new char[3]
charArray0[0] = 'u'
charArray0[1] = 'a'
charArray0[2] = 'n'
stringWriter1.write(charArray0)
stringWriter1.write((-2445))
StringEscapeUtils.unescapeXml(JObject(stringWriter1, JClass("java.io.Writer")), "org.apache.commons.lang.StringEscapeUtils")
StringEscapeUtils.unescapeHtml(JObject(stringWriter0, JClass("java.io.Writer")), "org.apache.commons.lang.StringEscapeUtils")
string2 = StringEscapeUtils.unescapeHtml("org.apache.commons.lang.StringEscapeUtils")
string3 = StringEscapeUtils.unescapeJavaScript("/")
string4 = StringEscapeUtils.unescapeJava("\"4R?.FG]jtookX")
stringWriter2 = None
stringWriter2 = StringWriter((-2445))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4
# --- translated method: test4 ---
string0 = StringEscapeUtils.unescapeJava("")
string1 = StringEscapeUtils.escapeJava_original("")
int0 = (-811)
stringWriter0 = None
stringWriter0 = StringWriter((-811))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3959
# --- translated method: test3959 ---
string0 = " \t\r\n\b"
string1 = StringEscapeUtils.escapeJava(" \t\r\n\b")

# Test 28
# --- translated method: test28_dup1 ---
string0 = "pG_\\q \""
string1 = StringEscapeUtils.unescapeCsv("pG_q \"")
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 6
# --- translated method: test6 ---
string0 = "239"
string1 = StringEscapeUtils.escapeJavaScript("239")
string2 = StringEscapeUtils.escapeXml("")
string3 = StringEscapeUtils.escapeJava("239")

# Test 52
# --- translated method: test52_dup2 ---
string0 = ",p# "
string1 = StringEscapeUtils.escapeJava(",p# ")

# Test 8
# --- translated method: test8_dup3 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 18978
# --- translated method: test18978 ---
string0 = StringEscapeUtils.unescapeHtml("<iG")
string1 = StringEscapeUtils.unescapeJava("<iG")
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string3 = StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.lang.String")))
string4 = StringEscapeUtils.escapeJavaScript("V_ :0(")
string5 = StringEscapeUtils.unescapeCsv("934")
string6 = StringEscapeUtils.escapeCsv("934")
string7 = StringEscapeUtils.unescapeCsv("<iG")
string8 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 1283
# --- translated method: test1283 ---
string0 = StringEscapeUtils.escapeSql("A1-O5.ccmyD3rn;5.")
string1 = StringEscapeUtils.escapeJava_original("")
string2 = StringEscapeUtils.escapeJava("A1-O5.ccmyD3rn;5.")
string3 = "~f.SESU fdt1\\q<K0^"
string4 = StringEscapeUtils.escapeJava("~f.SESU fdt1q<K0^")
stringEscapeUtils0 = StringEscapeUtils()
string5 = StringEscapeUtils.escapeJava("A1-O5.ccmyD3rn;5.")

# Test 2966
# --- translated method: test2966 ---
stringEscapeUtils0 = StringEscapeUtils()
string0 = StringEscapeUtils.escapeJavaScript("c0RwVD(&:3*vu_Jy,Q")
string1 = StringEscapeUtils.escapeJava("c0RwVD(&:3*vu_Jy,Q")
string2 = StringEscapeUtils.escapeJava("c0RwVD(&:3*vu_Jy,Q")

# Test 8
# --- translated method: test8_dup4 ---
string0 = StringEscapeUtils.escapeSql("mu")
string1 = StringEscapeUtils.escapeHtml("mu")
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 2
# --- translated method: test2_dup1 ---
string0 = StringEscapeUtils.escapeJava("-IQ&?ZOQa:4 zMFS")

# Test 34
# --- translated method: test34 ---
string0 = "s>cJx"
string1 = StringEscapeUtils.escapeJava("s>cJx")

# Test 6
# --- translated method: test6_dup1 ---
string0 = StringEscapeUtils.escapeCsv("`$Y?>L7qKmS")
string1 = StringEscapeUtils.unescapeJava("`$Y?>L7qKmS")
string2 = StringEscapeUtils.unescapeJavaScript("!cKg%4tl")
string3 = "]"
string4 = StringEscapeUtils.unescapeHtml("]")
string5 = StringEscapeUtils.unescapeHtml("`$Y?>L7qKmS")
string6 = StringEscapeUtils.escapeJava_original("[Defects4J_BugReport_Violation]")
writer0 = None
string7 = "Uacute"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.io.Writer")), "Uacute")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1243
# --- translated method: test1243 ---
string0 = "s(."
string1 = StringEscapeUtils.escapeSql("s(.")
string2 = StringEscapeUtils.escapeJavaScript("s(.")
string3 = StringEscapeUtils.escapeJava("s(.")

# Test 14
# --- translated method: test14 ---
string0 = "'"
string1 = StringEscapeUtils.escapeJava_original("'")
string2 = StringEscapeUtils.unescapeJava("'")
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("'", JClass("CharSequence")))
int0 = (-2795)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2795
stringWriter1.write("'", (-2795), (-2686))
} catch(Throwable t) {
verifyOracleException(t)

# Test 50
# --- translated method: test50 ---
string0 = StringEscapeUtils.unescapeJava("")
string1 = StringEscapeUtils.unescapeJavaScript("Rho")
string2 = StringEscapeUtils.escapeCsv("")
stringWriter0 = StringWriter()
stringWriter0.write((-4414))
stringWriter0.flush()
stringWriter1 = stringWriter0.append(JObject("Rho", JClass("CharSequence")), 0, 0)
stringWriter2 = stringWriter0.append(JObject("Rho", JClass("CharSequence")), 0, 0)
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "")

# Test 15906
# --- translated method: test15906 ---
string0 = StringEscapeUtils.escapeJava("&+ctR`")

# Test 11085
# --- translated method: test11085 ---
string0 = StringEscapeUtils.escapeCsv("|fIeuV#&)i@TP>I")
string1 = StringEscapeUtils.unescapeHtml("|fIeuV#&)i@TP>I")
string2 = StringEscapeUtils.escapeJava_original("4M]-wUL=!")
string3 = StringEscapeUtils.escapeJava_original("/")
string4 = StringEscapeUtils.unescapeCsv("t#I:6/xS8)cM.NGe")
string5 = StringEscapeUtils.unescapeCsv("tilde")
string6 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 22
# --- translated method: test22 ---
string0 = StringEscapeUtils.escapeJavaScript("8746")
string1 = StringEscapeUtils.escapeJava("8746")

# Test 6
# --- translated method: test6_dup2 ---
string0 = ""
string1 = StringEscapeUtils.escapeJava("")

# Test 42
# --- translated method: test42 ---
string0 = StringEscapeUtils.escapeJavaScript("")
string1 = StringEscapeUtils.unescapeJavaScript(JObject(None, JClass("java.lang.String")))
string2 = "c-atwO;hHf?xA34X\\"
string3 = StringEscapeUtils.escapeSql("c-atwO;hHf?xA34X")
string4 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
string5 = StringEscapeUtils.escapeJava("c-atwO;hHf?xA34X")

# Test 16573
# --- translated method: test16573 ---
string0 = "\\u00"
string1 = StringEscapeUtils.unescapeXml(string0)
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 4382
# --- translated method: test4382 ---
string0 = StringEscapeUtils.unescapeJavaScript(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.unescapeJavaScript(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.unescapeHtml(JObject(None, JClass("java.lang.String")))
string3 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 957
# --- translated method: test957 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 44
# --- translated method: test44_dup1 ---
stringEscapeUtils0 = StringEscapeUtils()
string0 = StringEscapeUtils.unescapeXml(";Ma?)9cTh(3ng(tw5")
string1 = StringEscapeUtils.unescapeXml("me6~94lzj0")
string2 = StringEscapeUtils.unescapeJava("KRJ'X+r_.o")
string3 = StringEscapeUtils.escapeJavaScript("''")
string4 = StringEscapeUtils.unescapeHtml("''")
stringWriter0 = StringWriter(3)
stringWriter1 = stringWriter0.append(JObject("''", JClass("CharSequence")))
stringWriter1.write("KRJ'X+r_.o", 3, 3)
StringEscapeUtils.escapeCsv(JObject(stringWriter0, JClass("java.io.Writer")), "")
StringEscapeUtils.escapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "S8-eiR[g:-z*oUYMm")
string5 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
string6 = StringEscapeUtils.escapeCsv("")
StringEscapeUtils.unescapeJava(JObject(stringWriter1, JClass("java.io.Writer")), "kq")
string7 = StringEscapeUtils.escapeJava_original(JObject(None, JClass("java.lang.String")))
string8 = "M`"
string9 = StringEscapeUtils.unescapeCsv("M`")
StringEscapeUtils.escapeXml(JObject(stringWriter0, JClass("java.io.Writer")), "kq")
string10 = StringEscapeUtils.escapeHtml("me6~94lzj0")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -821
stringWriter0.append(JObject(None, JClass("CharSequence")), (-821), 1331)
} catch(Throwable t) {
verifyOracleException(t)

# Test 22
# --- translated method: test22_dup1 ---
string0 = StringEscapeUtils.unescapeCsv("GpIvb")
string1 = StringEscapeUtils.unescapeJavaScript("FxSEr%a%226'C3^L9bO")
string2 = StringEscapeUtils.unescapeCsv("FxSEr%a%226'C3^L9bO")
string3 = "spades"
string4 = StringEscapeUtils.unescapeCsv("spades")
string5 = StringEscapeUtils.escapeJava("FxSEr%a%226'C3^L9bO")

# Test 2
# --- translated method: test2_dup2 ---
stringWriter0 = StringWriter()
string0 = "defects4j.instrumentation.enabled"
string1 = StringEscapeUtils.escapeJava("defects4j.instrumentation.enabled")

# Test 1769
# --- translated method: test1769 ---
string0 = StringEscapeUtils.escapeJava("^")

# Test 18
# --- translated method: test18 ---
string0 = "\\u00"
string1 = StringEscapeUtils.escapeJava(string0)

# Test 4
# --- translated method: test4_dup1 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 64
# --- translated method: test64 ---
string0 = StringEscapeUtils.unescapeHtml("")
string1 = StringEscapeUtils.escapeJava_original("")
string2 = StringEscapeUtils.escapeJava("")

# Test 8
# --- translated method: test8_dup5 ---
string0 = "2@loqz'Bw8y]TD("
string1 = StringEscapeUtils.escapeJava("2@loqz'Bw8y]TD(")

# Test 4
# --- translated method: test4_dup2 ---
string0 = "sup3"
string1 = StringEscapeUtils.unescapeJava("sup3")
string2 = StringEscapeUtils.escapeJava_original("sup3")
int0 = (-715)
stringWriter0 = None
stringWriter0 = StringWriter((-715))
} catch(Throwable t) {
verifyOracleException(t)

# Test 327
# --- translated method: test327 ---
string0 = StringEscapeUtils.unescapeJava("to}H-F~")
string1 = StringEscapeUtils.escapeJava_original("B:LNL/4MQ|a+")
string2 = "_&eNy#0;)/wAnfU"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.unescapeJavaScript(JObject(None, JClass("java.io.Writer")), "_&eNy#0;)/wAnfU")

# Test 26
# --- translated method: test26 ---
string0 = ""
string1 = StringEscapeUtils.escapeJavaScript("")
string2 = StringEscapeUtils.escapeCsv("")
string3 = StringEscapeUtils.unescapeCsv("")
string4 = "U{Yuj$xDM=)L"
string5 = StringEscapeUtils.escapeXml("U{Yuj$xDM=)L")
string6 = StringEscapeUtils.escapeXml("int")
int0 = (-383)
stringWriter0 = None
stringWriter0 = StringWriter((-383))
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
string0 = StringEscapeUtils.unescapeJava("to}H-F~")
string1 = StringEscapeUtils.escapeJava_original("_|:{jwb64!HgR'$}")
string2 = "_&eNy#0;)/wAnfU"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.unescapeJavaScript(JObject(None, JClass("java.io.Writer")), "_&eNy#0;)/wAnfU")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
string0 = StringEscapeUtils.unescapeJava("to}H-F~")
string1 = StringEscapeUtils.escapeJava_original("_|:{jwb64!HgR'$}")
string2 = "_&eNy#0;)/wAnfU"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.unescapeJavaScript(JObject(None, JClass("java.io.Writer")), "_&eNy#0;)/wAnfU")

# Test 569
# --- translated method: test569 ---
string0 = StringEscapeUtils.unescapeCsv("")
stringEscapeUtils0 = StringEscapeUtils()
string1 = StringEscapeUtils.escapeJava("BVc.d?q `:*")
string2 = StringEscapeUtils.escapeSql("x+Zu@efW~EA1#")
stringEscapeUtils1 = StringEscapeUtils()
string3 = StringEscapeUtils.unescapeJavaScript("BVc.d?q `:*")
string4 = StringEscapeUtils.unescapeXml("BVc.d?q `:*")
string5 = StringEscapeUtils.escapeJava("BVc.d?q `:*")

# Test 60
# --- translated method: test60 ---
string0 = "'"
string1 = StringEscapeUtils.escapeSql("'")
string2 = StringEscapeUtils.escapeJava("''")
string3 = StringEscapeUtils.escapeJava("[Defects4J_BugReport_Violation]")

# Test 34
# --- translated method: test34_dup1 ---
stringWriter0 = StringWriter()
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "oline")

# Test 1053
# --- translated method: test1053 ---
string0 = StringEscapeUtils.escapeJava("E")

# Test 66
# --- translated method: test66_dup1 ---
string0 = StringEscapeUtils.escapeSql("defects4j.instrumentation.enabled")
string1 = "FXO9(j~4e`X=FO\\B"
string2 = StringEscapeUtils.unescapeJavaScript("FXO9(j~4e`X=FOB")
string3 = StringEscapeUtils.escapeJava_original("FXO9(j~4e`X=FOB")
writer0 = None
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
StringEscapeUtils.escapeCsv(JObject(None, JClass("java.io.Writer")), "W{J[*oD!>gd6;")
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
string0 = " qpS"
string1 = StringEscapeUtils.escapeJava(" qpS")

# Test 6
# --- translated method: test6_dup3 ---
string0 = " qpS"
string1 = StringEscapeUtils.escapeJava(" qpS")

# Test 14572
# --- translated method: test14572 ---
string0 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeHtml(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 14594
# --- translated method: test14594 ---
string0 = StringEscapeUtils.escapeHtml(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string3 = StringEscapeUtils.escapeXml(JObject(None, JClass("java.lang.String")))
stringWriter0 = StringWriter()
string4 = StringEscapeUtils.escapeJava("")

# Test 10842
# --- translated method: test10842 ---
string0 = StringEscapeUtils.escapeHtml(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string3 = StringEscapeUtils.escapeXml(JObject(None, JClass("java.lang.String")))
stringWriter0 = StringWriter()
string4 = StringEscapeUtils.escapeJava("")

# Test 13146
# --- translated method: test13146 ---
string0 = "defects4j.instrumentation.enabled"
string1 = StringEscapeUtils.escapeJava("defects4j.instrumentation.enabled")
string2 = StringEscapeUtils.escapeJava("defects4j.instrumentation.enabled")

# Test 96
# --- translated method: test96 ---
string0 = StringEscapeUtils.escapeJava("r'WE=6>|8PU66]e2")

# Test 6
# --- translated method: test6_dup4 ---
string0 = StringEscapeUtils.escapeJava("")

# Test 4
# --- translated method: test4_dup3 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 40
# --- translated method: test40_dup2 ---
stringWriter0 = StringWriter(0)
string0 = StringEscapeUtils.escapeCsv("")
stringWriter0.close()
stringWriter0.write("")
stringWriter1 = stringWriter0.append(JObject("", JClass("CharSequence")))
StringEscapeUtils.escapeCsv(JObject(stringWriter1, JClass("java.io.Writer")), "")
StringEscapeUtils.escapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "X,1)>m}/hyYFMY")
StringEscapeUtils.unescapeHtml(JObject(stringWriter1, JClass("java.io.Writer")), "CQm*w!>a4th.q[9t")
string1 = StringEscapeUtils.escapeCsv("CQm*w!>a4th.q[9t")
string2 = StringEscapeUtils.unescapeJava("CQm*w!>a4th.q[9t")
charArray0 = new char[4]
charArray0[0] = 'Y'
charArray0[1] = '~'
charArray0[2] = '!'
charArray0[3] = ''
# Undeclared exception: java.lang.IndexOutOfBoundsException
# no message in exception (getMessage() returned null)
stringWriter0.write(charArray0, (-4257), 0)

# Test 28
# --- translated method: test28_dup2 ---
string0 = ""
string1 = StringEscapeUtils.escapeCsv("")
string2 = StringEscapeUtils.escapeCsv("")
string3 = StringEscapeUtils.escapeXml("")
string4 = StringEscapeUtils.escapeCsv("")
string5 = StringEscapeUtils.unescapeXml("")
string6 = StringEscapeUtils.escapeHtml("")
string7 = StringEscapeUtils.unescapeCsv("eacute")
string8 = StringEscapeUtils.unescapeXml("eacute")
string9 = StringEscapeUtils.unescapeCsv("")
stringWriter0 = StringWriter()
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "%O")

# Test 18
# --- translated method: test18_dup1 ---
string0 = ""
string1 = StringEscapeUtils.unescapeHtml("")
string2 = StringEscapeUtils.unescapeJavaScript("")
string3 = StringEscapeUtils.escapeJavaScript("")
string4 = StringEscapeUtils.unescapeJava("")
string5 = StringEscapeUtils.unescapeXml("")
string6 = StringEscapeUtils.unescapeJava(JObject(None, JClass("java.lang.String")))
string7 = "mdash"
string8 = StringEscapeUtils.escapeJava_original("mdash")
stringWriter0 = StringWriter(2035)
stringWriter0.close()
stringWriter0.write("")
stringWriter0.flush()
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "")

# Test 4
# --- translated method: test4_dup4 ---
string0 = StringEscapeUtils.escapeXml("k~+z:")
string1 = "F2|a:/|xR#+^F8R"
string2 = StringEscapeUtils.unescapeHtml("F2|a:/|xR#+^F8R")
string3 = StringEscapeUtils.escapeJava("=Y8uZ3^l&*1Fy")

# Test 18854
# --- translated method: test18854 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeJavaScript("")
stringWriter0 = StringWriter(1954)
string2 = "Y\":^:8"
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "Y\":^:8")

# Test 368
# --- translated method: test368 ---
string0 = StringEscapeUtils.unescapeXml("m?D@HM)Hy kKgJfk'SA")
string1 = StringEscapeUtils.escapeJava("m?D@HM)Hy kKgJfk'SA")

# Test 62
# --- translated method: test62 ---
string0 = StringEscapeUtils.escapeXml("]%(qhXv&d%K[F43")
string1 = StringEscapeUtils.escapeJava_original("]%(qhXv&d%K[F43")
string2 = StringEscapeUtils.escapeJava("]%(qhXv&d%K[F43")

# Test 12
# --- translated method: test12_dup1 ---
string0 = StringEscapeUtils.unescapeXml("m?D@HM)Hy kKgJfk'SA")
string1 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))

# Test 601
# --- translated method: test601 ---
string0 = "'S=?QK1>B"
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('=')
stringWriter1.flush()
int0 = 0
stringWriter2 = StringWriter()
string1 = StringEscapeUtils.escapeJava("'S=?QK1>B")

# Test 96
# --- translated method: test96_dup1 ---
stringWriter0 = StringWriter(0)
string0 = ""
string1 = StringEscapeUtils.unescapeCsv("")
charBuffer0 = CharBuffer.wrap(JObject("", JClass("CharSequence")))
stringWriter1 = stringWriter0.append(JObject(charBuffer0, JClass("CharSequence")), 0, 0)
StringEscapeUtils.escapeJava(JObject(stringWriter1, JClass("java.io.Writer")), "")

# Test 74
# --- translated method: test74 ---
stringWriter0 = StringWriter(3740)
stringWriter1 = stringWriter0.append(' ')
string0 = StringEscapeUtils.escapeJava("prime")

# Test 1535
# --- translated method: test1535 ---
stringWriter0 = StringWriter(0)
stringWriter0.write(",7,w[q0f5_")
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
stringWriter1 = StringWriter()
string1 = StringEscapeUtils.escapeHtml("-gN_j")
string2 = StringEscapeUtils.escapeJavaScript("/9S6D8h^4#opJ")
StringEscapeUtils.escapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "-gN_j")
string3 = ""
string4 = StringEscapeUtils.escapeJava("")

# Test 731
# --- translated method: test731 ---
string0 = "\\u000"
string1 = StringEscapeUtils.unescapeCsv(string0)
string2 = StringEscapeUtils.escapeJava(string0)
string3 = StringEscapeUtils.escapeJava_original("\\u000")
stringWriter0 = StringWriter(0)
stringWriter1 = stringWriter0.append('0')
string4 = None
stringWriter1.write("\\\\u000")
StringEscapeUtils.escapeCsv(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
stringWriter2 = stringWriter0.append(JObject(string1, JClass("CharSequence")), 0, 0)
stringWriter1.write(0)
stringWriter0.write("", 0, 0)
StringEscapeUtils.unescapeXml(JObject(stringWriter0, JClass("java.io.Writer")), "Auml")
string5 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
