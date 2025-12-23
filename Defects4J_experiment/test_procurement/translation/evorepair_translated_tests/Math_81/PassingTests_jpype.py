# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_81\PassingTests.java

from java.io import File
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
from org.apache.commons.math.linear import AbstractRealMatrix
from org.apache.commons.math.linear import Array2DRowRealMatrix
from org.apache.commons.math.linear import ArrayRealVector
from org.apache.commons.math.linear import BlockRealMatrix
from org.apache.commons.math.linear import DecompositionSolver
from org.apache.commons.math.linear import DefaultRealMatrixPreservingVisitor
from org.apache.commons.math.linear import EigenDecompositionImpl
from org.apache.commons.math.linear import OpenMapRealMatrix
from org.apache.commons.math.linear import OpenMapRealVector
from org.apache.commons.math.linear import RealMatrix
from org.apache.commons.math.linear import RealMatrixPreservingVisitor
from org.apache.commons.math.linear import RealVector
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

# Test 1892
# --- translated method: test1892 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-1372.985)
doubleArray0[1] = (-1372.985)
doubleArray0[2] = (-4568.06)
doubleArray0[3] = (-368.1121)
doubleArray0[4] = (-1172.6854475396856)
doubleArray0[5] = 324.87129939
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(arrayRealVector0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1372.985))

# Test 1518
# --- translated method: test1518 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-1372.985)
doubleArray0[1] = 0.0
doubleArray0[2] = (-4568.06)
doubleArray0[3] = (-368.1121)
doubleArray0[4] = (-1172.6854475396856)
doubleArray0[5] = 324.87129939
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(arrayRealVector0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1372.985))
realVector0 = arrayRealVector0.mapAsin()
realMatrix1 = eigenDecompositionImpl0.getV()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray0, (double[]) None, (-368.1121))

# Test 1678
# --- translated method: test1678 ---
openMapRealMatrix0 = OpenMapRealMatrix(17, 17)
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = JDouble(17)
doubleArray0[1] = JDouble(17)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, Double.NEGATIVE_INFINITY)

# Test 2245
# --- translated method: test2245 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-1372.985)
doubleArray0[1] = 0.0
doubleArray0[2] = (-4568.06)
doubleArray0[3] = (-368.1121)
doubleArray0[1] = (-1172.6854475396856)
doubleArray0[5] = 324.87129939
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(arrayRealVector0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1372.985))
realVector0 = arrayRealVector0.mapAsin()
realMatrix1 = eigenDecompositionImpl0.getV()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray0, doubleArray0, (-4.313005153209192))

# Test 1946
# --- translated method: test1946 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-1372.985)
doubleArray0[1] = 0.0
doubleArray0[2] = (-4568.06)
doubleArray0[3] = 0.5
doubleArray0[4] = (-1172.6854475396856)
doubleArray0[5] = 324.87129939
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(arrayRealVector0)
arrayRealVector1 = ArrayRealVector(doubleArray0, True)
double0 = arrayRealVector0.getLInfDistance(arrayRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1372.985))

# Test 1350
# --- translated method: test1350 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-1372.985)
doubleArray0[1] = (-1372.985)
doubleArray0[2] = (-4568.06)
doubleArray0[3] = (-368.1121)
doubleArray0[4] = (-1172.6854475396856)
doubleArray0[5] = 324.87129939
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(arrayRealVector0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1372.985))

# Test 1219
# --- translated method: test1219 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 1034.030639
doubleArray0[2] = (-528.0162846854)
doubleArray0[3] = 1.0E-12
openMapRealVector0 = OpenMapRealVector(doubleArray0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, Double.NEGATIVE_INFINITY)

# Test 807
# --- translated method: test807 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = (-1372.985)
doubleArray0[1] = 0.0
doubleArray0[2] = (-4568.06)
doubleArray0[3] = (-368.1121)
doubleArray0[4] = (-1172.6854475396856)
doubleArray0[5] = 324.87129939
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(arrayRealVector0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1372.985))
realVector0 = arrayRealVector0.mapAsin()
realMatrix1 = eigenDecompositionImpl0.getV()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray0, doubleArray0, (-4.313005153209192))

# Test 1333
# --- translated method: test1333 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = 1959.35
doubleArray0[1] = (-687.2)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 1959.35
doubleArray1[1] = 2946.06513
doubleArray1[2] = 1959.35
doubleArray1[3] = 1044.807822652459
doubleArray1[4] = 2946.06513
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, 100.0)

# Test 2
# --- translated method: test2 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = (-2281.0)
doubleArray0[1] = 2.2250738585072014E-308
doubleArray0[2] = 0.0
doubleArray0[3] = 312.692
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, 2.2250738585072014E-308)

# Test 6
# --- translated method: test6 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, 0.0)

# Test 12031
# --- translated method: test12031 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = 24.709358945620608
doubleArray2 = JArrayJObject((4), JClass("JDouble"))
doubleArray2[0] = 1.05
doubleArray2[1] = 1794.582444
doubleArray2[2] = 1.0E-12
doubleArray2[3] = 24.709358945620608
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1.0E-12)
realMatrix0 = eigenDecompositionImpl0.getV()
realMatrix1 = eigenDecompositionImpl0.getD()
realMatrix2 = eigenDecompositionImpl0.getD()
realMatrix3 = eigenDecompositionImpl0.getVT()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray2, doubleArray2, 24.709358945620608)

# Test 11884
# --- translated method: test11884 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = 1.05
doubleArray1[1] = 1794.582444
doubleArray1[2] = 1.0E-12
doubleArray1[3] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, 1.0E-12)
decompositionSolver0 = eigenDecompositionImpl0.getSolver()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray1, 1.05)

# Test 11714
# --- translated method: test11714 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray1[1] = 1794.582444
doubleArray1[2] = 1.0E-12
doubleArray1[3] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, 1.0E-12)
decompositionSolver0 = eigenDecompositionImpl0.getSolver()
realMatrix0 = eigenDecompositionImpl0.getV()
realMatrix1 = eigenDecompositionImpl0.getVT()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray0, 1425.807141)

# Test 11152
# --- translated method: test11152 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray2 = JArrayJObject((4), JClass("JDouble"))
doubleArray2[0] = 1.05
doubleArray2[1] = (-1.0)
doubleArray2[2] = 1.0E-12
doubleArray2[3] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1.0E-12)
realMatrix0 = eigenDecompositionImpl0.getVT()
realMatrix1 = eigenDecompositionImpl0.getV()
realMatrix2 = eigenDecompositionImpl0.getV()
decompositionSolver0 = eigenDecompositionImpl0.getSolver()
realMatrix3 = eigenDecompositionImpl0.getD()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray2, doubleArray2, (-1.0))

# Test 12751
# --- translated method: test12751 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray1[1] = (-1.0)
doubleArray1[2] = 1.0E-12
doubleArray1[3] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, 1.0E-12)
realMatrix0 = eigenDecompositionImpl0.getV()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray0, doubleArray0, 0.03566077111911912)

# Test 11855
# --- translated method: test11855 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray2 = JArrayJObject((4), JClass("JDouble"))
doubleArray2[0] = 1.1569941068170844
doubleArray2[1] = (-1.0)
doubleArray2[2] = 1.0E-12
doubleArray2[3] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1.0E-12)
realMatrix0 = eigenDecompositionImpl0.getV()
realMatrix1 = eigenDecompositionImpl0.getD()
realMatrix2 = eigenDecompositionImpl0.getD()
decompositionSolver0 = eigenDecompositionImpl0.getSolver()
realMatrix3 = eigenDecompositionImpl0.getD()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(realMatrix0, (-1.0))

# Test 8135
# --- translated method: test8135 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray2 = JArrayJObject((4), JClass("JDouble"))
doubleArray2[0] = 1.05
doubleArray2[1] = (-1.0)
doubleArray2[2] = 1.0E-12
doubleArray2[3] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1.0E-12)
realMatrix0 = eigenDecompositionImpl0.getV()
decompositionSolver0 = eigenDecompositionImpl0.getSolver()
realMatrix1 = eigenDecompositionImpl0.getD()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray2, doubleArray2, Double.NEGATIVE_INFINITY)

# Test 7669
# --- translated method: test7669 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = 24.709358945620608
doubleArray2 = JArrayJObject((4), JClass("JDouble"))
doubleArray2[0] = 1.05
doubleArray2[1] = 1794.582444
doubleArray2[2] = 1.0E-12
doubleArray2[3] = 24.709358945620608
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1.0E-12)
realMatrix0 = eigenDecompositionImpl0.getD()
realMatrix1 = eigenDecompositionImpl0.getVT()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray2, doubleArray2, 24.709358945620608)

# Test 6041
# --- translated method: test6041 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
double0 = (-1.0)
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray2 = JArrayJObject((4), JClass("JDouble"))
doubleArray2[0] = 1.05
doubleArray2[1] = 1794.582444
doubleArray2[2] = 1.0E-12
doubleArray2[3] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1.0E-12)

# Test 6001
# --- translated method: test6001 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray2 = JArrayJObject((4), JClass("JDouble"))
doubleArray2[0] = (-1.0)
doubleArray2[1] = 1794.582444
doubleArray2[2] = 1.0E-12
doubleArray2[3] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1.0E-12)
realMatrix0 = eigenDecompositionImpl0.getD()
doubleArray3 = JArrayJObject((1), JClass("JDouble"))
doubleArray3[0] = (-783.0)
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray3, doubleArray0, 1794.582444)

# Test 4925
# --- translated method: test4925 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray2 = JArrayJObject((4), JClass("JDouble"))
doubleArray2[0] = 1.05
doubleArray2[1] = 1794.582444
doubleArray2[2] = 1.0E-12
doubleArray2[3] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1.0E-12)
realMatrix0 = eigenDecompositionImpl0.getD()
realMatrix1 = eigenDecompositionImpl0.getVT()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray1, (-701.1526776773))

# Test 1325
# --- translated method: test1325 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = (-1.0)
doubleArray1[1] = (-1.0)
doubleArray1[2] = (-1.0)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, 1.0E-12)
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray1, (-1.0))

# Test 4
# --- translated method: test4 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, 2867.338809362)

# Test 2997
# --- translated method: test2997 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-4497.75768)
doubleArray0[1] = 0.8841317230807493
doubleArray0[2] = 0.0
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, False)
realVector0 = arrayRealVector0.mapCbrt()
realVector1 = arrayRealVector1.mapAbs()
realMatrix0 = arrayRealVector1.outerProduct(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
realVector2 = arrayRealVector3.mapFloor()
realVector3 = arrayRealVector1.mapSqrt()
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-447244.2560523071))

# Test 3004
# --- translated method: test3004 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-4497.75768)
doubleArray0[1] = 0.8841317230807493
doubleArray0[2] = 0.0
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, False)
realMatrix0 = arrayRealVector1.outerProduct(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
arrayRealVector4 = JObject(arrayRealVector1.mapFloor(), JClass("org.apache.commons.math.linear.ArrayRealVector"))
arrayRealVector5 = ArrayRealVector(arrayRealVector4, False)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-447244.2560523071))

# Test 2889
# --- translated method: test2889 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-4497.75768)
doubleArray0[1] = 0.8841317230807493
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, False)
realMatrix0 = arrayRealVector1.outerProduct(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
realVector0 = arrayRealVector3.mapFloor()
realVector1 = arrayRealVector1.mapSqrt()
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-447244.2560523071))

# Test 2736
# --- translated method: test2736 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-1633.712380383803)
doubleArray0[1] = 2.2250738585072014E-308
doubleArray0[2] = (-944.2667838844866)
doubleArray0[3] = 676.9265
doubleArray0[4] = (-1092.2789913138)
doubleArray0[5] = 4137.77614
doubleArray0[6] = 2.2250738585072014E-308
doubleArray0[7] = 0.0
doubleArray0[8] = (-1681.2544761659)
doubleArray1 = JArrayJObject((8), JClass("JDouble"))
doubleArray1[0] = (-1681.2544761659)
doubleArray1[1] = 4137.77614
doubleArray1[2] = 0.0
doubleArray1[3] = 2.2250738585072014E-308
doubleArray1[4] = (-1092.2789913138)
doubleArray1[5] = (-1633.712380383803)
doubleArray1[6] = 0.0
doubleArray1[7] = 4137.77614
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, 1600.0445741933)
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray0, (-1.279533404568032E13))

# Test 2565
# --- translated method: test2565 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-4497.75768)
doubleArray0[1] = 0.8841317230807493
doubleArray0[2] = 0.0
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, False)
realVector0 = arrayRealVector0.mapCbrt()
realMatrix0 = arrayRealVector1.outerProduct(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
realVector1 = arrayRealVector3.mapFloor()
realVector2 = arrayRealVector1.mapSqrt()
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-447244.2560523071))

# Test 2928
# --- translated method: test2928 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-4496.350564836048)
doubleArray0[1] = 2.9282556938956015
doubleArray0[2] = 0.0
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, False)
realMatrix0 = arrayRealVector1.outerProduct(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
realVector0 = arrayRealVector3.mapFloor()
realVector1 = arrayRealVector1.mapSqrt()
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-447244.2560523071))

# Test 2133
# --- translated method: test2133 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-4497.75768)
doubleArray0[1] = 0.8841317230807493
doubleArray0[2] = 0.0
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, False)
realMatrix0 = arrayRealVector1.outerProduct(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
realVector0 = arrayRealVector3.mapFloor()
realVector1 = arrayRealVector1.mapSqrt()
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-447244.2560523071))

# Test 2598
# --- translated method: test2598 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-4497.75768)
doubleArray0[1] = 158.117598014772
doubleArray0[2] = 0.0
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, False)
realMatrix0 = arrayRealVector1.outerProduct(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
realVector0 = arrayRealVector1.mapSqrt()
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-447244.2560523071))

# Test 2959
# --- translated method: test2959 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-4497.75768)
doubleArray0[1] = (-4497.75768)
doubleArray0[2] = 0.0
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
doubleArray1 = JArrayJObject((8), JClass("JDouble"))
doubleArray1[0] = (-4497.75768)
doubleArray1[1] = (-4497.75768)
doubleArray1[2] = (-4497.75768)
doubleArray1[3] = (-4497.75768)
doubleArray1[4] = (-1718.2762892426206)
doubleArray1[5] = (-1718.2762892426206)
doubleArray1[6] = (-4497.75768)
doubleArray1[7] = (-4497.75768)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, (-1718.2762892426206))

# Test 6
# --- translated method: test6_dup1 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-4497.75768)
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = (-430.6609092805)
doubleArray0[4] = Double.POSITIVE_INFINITY
doubleArray0[5] = (-1.0)
doubleArray0[6] = 699.5706642890534
doubleArray0[7] = 1.0E-12
doubleArray0[8] = 0.0
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, 0.0)

# Test 3047
# --- translated method: test3047 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = openMapRealVector0.mapAdd(JDouble(doubleArray1[0]))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector2)
openMapRealVector3 = openMapRealVector2.mapLog1pToSelf()
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.2869605062)

# Test 3036
# --- translated method: test3036 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
int0 = 207
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 2877.60953002)

# Test 3035
# --- translated method: test3035 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(doubleArray1, (-1.0))
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 1.0E-12)

# Test 3022
# --- translated method: test3022 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
double0 = 0.0
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
openMapRealVector2 = openMapRealVector1.mapTan()
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.2869605062)

# Test 3008
# --- translated method: test3008 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealMatrix1 = openMapRealVector2.outerproduct(openMapRealVector0)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 2.2250738585072014E-308)

# Test 2950
# --- translated method: test2950 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
defaultRealMatrixPreservingVisitor0 = DefaultRealMatrixPreservingVisitor()
double0 = openMapRealMatrix0.walkInRowOrder(JObject(defaultRealMatrixPreservingVisitor0, JClass("org.apache.commons.math.linear.RealMatrixPreservingVisitor")))
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, JDouble(doubleArray1[1]))

# Test 2828
# --- translated method: test2828 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 2159.91739
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 36.7729603907772
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(36.7729603907772, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.28696051)

# Test 2388
# --- translated method: test2388 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(doubleArray1, (-1.0))
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
int0 = 207
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 0.0)

# Test 2292
# --- translated method: test2292 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.2869605062)

# Test 2181
# --- translated method: test2181 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 3.8065507102740516E-24)

# Test 2189
# --- translated method: test2189 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
openMapRealVector2 = openMapRealVector1.mapTan()
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.2869605062)

# Test 2162
# --- translated method: test2162 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
defaultRealMatrixPreservingVisitor0 = DefaultRealMatrixPreservingVisitor()
double0 = openMapRealMatrix0.walkInRowOrder(JObject(defaultRealMatrixPreservingVisitor0, JClass("org.apache.commons.math.linear.RealMatrixPreservingVisitor")))
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.2869605062)

# Test 1861
# --- translated method: test1861 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.28696051)

# Test 1745
# --- translated method: test1745 ---
doubleArray0 = JArrayJObject((10), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[9] = 2159.91739
doubleArray0[2] = 2159.91739
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.28696051)

# Test 1568
# --- translated method: test1568 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2159.91739
doubleArray0[2] = 2159.91739
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.28696051)

# Test 1304
# --- translated method: test1304 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
doubleArray1 = JArray(JClass("java.lang.Double"))(4)
doubleArray1[0] = JObject(35.08129779, JClass("java.lang.Double"))
doubleArray1[1] = JObject(Double.NaN, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(0.0, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 582.2869605062)

# Test 2415
# --- translated method: test2415 ---
double0 = Double((-3355.289673126))
double1 = Double((-1669.862747776))
double2 = Double(3107.329608)
double3 = Double((-3355.289673126))
double4 = Double(2501.691118976)
doubleArray0 = JArray(JClass("java.lang.Double"))(8)
doubleArray0[0] = double4
doubleArray0[1] = double4
doubleArray0[2] = double1
doubleArray0[3] = double4
doubleArray0[4] = double2
doubleArray0[5] = double2
doubleArray0[6] = double2
doubleArray0[7] = double2
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(doubleArray0, (-3363.1219223))
openMapRealMatrix0 = openMapRealVector1.outerproduct(openMapRealVector2)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, JDouble(doubleArray0[2]))

# Test 3021
# --- translated method: test3021 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
double0 = Double(2161.21538227792)
doubleArray1 = JArray(JClass("java.lang.Double"))(5)
doubleArray1[0] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[1] = JObject(4695.52, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(2161.21538227792, JClass("java.lang.Double"))
doubleArray1[4] = JObject(35.08129779, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = OpenMapRealVector(doubleArray1, 0.0)
openMapRealMatrix0 = openMapRealVector2.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 0.0)

# Test 2574
# --- translated method: test2574 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
double0 = Double(2161.21538227792)
doubleArray1 = JArray(JClass("java.lang.Double"))(5)
doubleArray1[0] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[1] = JObject(4695.52, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(2161.21538227792, JClass("java.lang.Double"))
doubleArray1[4] = JObject(35.08129779, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = OpenMapRealVector(doubleArray1, 0.0)
openMapRealMatrix0 = openMapRealVector2.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 0.0)

# Test 3210
# --- translated method: test3210 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-3363.1219223)
doubleArray1 = JArray(JClass("java.lang.Double"))(9)
doubleArray1[0] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[1] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[3] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[4] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[5] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[6] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[7] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[8] = JObject((-3363.1219223), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(doubleArray1, (-1030.661580308))
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, (-3363.1219223))
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
doubleArray2[0] = JDouble(doubleArray1[3])
doubleArray2[1] = JDouble(doubleArray1[6])
doubleArray2[2] = JDouble(doubleArray1[7])
doubleArray2[3] = 1.0E-12
doubleArray2[4] = JDouble(207)
doubleArray2[5] = JDouble(doubleArray1[2])
boolean0 = openMapRealVector0.isInfinite()
doubleArray2[6] = 12.5663706
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1260.002)

# Test 3243
# --- translated method: test3243 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, Double.NEGATIVE_INFINITY)

# Test 707
# --- translated method: test707 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[1] = 2123.733640172258
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, 0.0)

# Test 3258
# --- translated method: test3258 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-3363.1219223)
doubleArray1 = JArray(JClass("java.lang.Double"))(9)
doubleArray1[0] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[1] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[3] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[4] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[5] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[6] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[7] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[8] = JObject((-3363.1219223), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(doubleArray1, (-1030.661580308))
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, (-3363.1219223))
openMapRealVector2 = OpenMapRealVector(doubleArray1, 4.622682971725176E-20)
openMapRealMatrix1 = openMapRealVector1.outerproduct(openMapRealVector0)
eigenDecompositionImpl1 = EigenDecompositionImpl(openMapRealMatrix1, JDouble(doubleArray1[1]))

# Test 3406
# --- translated method: test3406 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
double0 = Double(2161.21538227792)
doubleArray1 = JArray(JClass("java.lang.Double"))(5)
doubleArray1[0] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[1] = JObject(4695.52, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(2161.21538227792, JClass("java.lang.Double"))
doubleArray1[4] = JObject(35.08129779, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = OpenMapRealVector(doubleArray1, 0.0)
openMapRealMatrix0 = openMapRealVector2.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 0.0)
realMatrix0 = eigenDecompositionImpl0.getVT()
double1 = eigenDecompositionImpl0.getDeterminant()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray0, doubleArray0, JDouble(doubleArray1[2]))

# Test 2801
# --- translated method: test2801 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-3363.1219223)
doubleArray1 = JArray(JClass("java.lang.Double"))(9)
doubleArray1[0] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[1] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[3] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[4] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[5] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[6] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[7] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[8] = JObject((-3363.1219223), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(doubleArray1, (-1030.661580308))
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, (-3363.1219223))
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
doubleArray2[0] = JDouble(doubleArray1[3])
doubleArray2[1] = JDouble(doubleArray1[6])
doubleArray2[2] = JDouble(doubleArray1[7])
doubleArray2[3] = 1.0E-12
doubleArray2[4] = JDouble(207)
doubleArray2[5] = JDouble(doubleArray1[2])
doubleArray2[6] = 12.566370614359172
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray0, doubleArray2, 1260.002)

# Test 2402
# --- translated method: test2402 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-3363.1219223)
doubleArray1 = JArray(JClass("java.lang.Double"))(9)
doubleArray1[0] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[1] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[3] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[4] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[5] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[6] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[7] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[8] = JObject((-3363.1219223), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(doubleArray1, (-1030.661580308))
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, (-3363.1219223))

# Test 1788
# --- translated method: test1788 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[1] = 2123.733640172258
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
doubleArray1 = JArray(JClass("java.lang.Double"))(8)
doubleArray1[0] = JObject(2123.733640172258, JClass("java.lang.Double"))
doubleArray1[1] = JObject(2123.733640172258, JClass("java.lang.Double"))
doubleArray1[2] = JObject(2123.733640172258, JClass("java.lang.Double"))
doubleArray1[3] = JObject(2123.733640172258, JClass("java.lang.Double"))
doubleArray1[4] = JObject(2123.733640172258, JClass("java.lang.Double"))
doubleArray1[5] = JObject(2123.733640172258, JClass("java.lang.Double"))
doubleArray1[6] = JObject(2123.733640172258, JClass("java.lang.Double"))
doubleArray1[7] = JObject(2123.733640172258, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 2123.733640172258)
eigenDecompositionImpl1 = EigenDecompositionImpl(openMapRealMatrix0, Double.NaN)

# Test 1720
# --- translated method: test1720 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
double0 = Double(2161.21538227792)
doubleArray1 = JArray(JClass("java.lang.Double"))(5)
doubleArray1[0] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[1] = JObject(4695.52, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(2161.21538227792, JClass("java.lang.Double"))
doubleArray1[4] = JObject(35.08129779, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = OpenMapRealVector(doubleArray1, 0.0)
openMapRealMatrix0 = openMapRealVector2.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 0.0)

# Test 3419
# --- translated method: test3419 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-3363.1219223)
doubleArray1 = JArray(JClass("java.lang.Double"))(9)
doubleArray1[0] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[1] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[3] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[4] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[5] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[6] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[7] = JObject((-3363.1219223), JClass("java.lang.Double"))
doubleArray1[8] = JObject((-3363.1219223), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealMatrix0 = openMapRealVector0.outerproduct(openMapRealVector0)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, (-3363.1219223))

# Test 2531
# --- translated method: test2531 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[8] = 0.0
doubleArray0[1] = 2161.21538227792
doubleArray0[2] = 0.0
doubleArray0[3] = 4695.52
doubleArray0[4] = Double.NaN
doubleArray0[5] = 0.0
doubleArray0[6] = 35.08129779
doubleArray0[7] = 0.0
double0 = Double(2161.21538227792)
doubleArray1 = JArray(JClass("java.lang.Double"))(5)
doubleArray1[0] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[1] = JObject(4695.52, JClass("java.lang.Double"))
doubleArray1[2] = JObject(0.0, JClass("java.lang.Double"))
doubleArray1[3] = JObject(2161.21538227792, JClass("java.lang.Double"))
doubleArray1[4] = JObject(35.08129779, JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = OpenMapRealVector(doubleArray1, 0.0)
openMapRealMatrix0 = openMapRealVector2.outerproduct(openMapRealVector1)
eigenDecompositionImpl0 = EigenDecompositionImpl(openMapRealMatrix0, 0.0)
double1 = eigenDecompositionImpl0.getDeterminant()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray0, doubleArray0, JDouble(doubleArray1[2]))

# Test 2
# --- translated method: test2_dup1 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 2501.691118976
doubleArray0[2] = (-3363.1219223)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, (-3363.1219223))

# Test 142
# --- translated method: test142 ---
doubleArray0 = JArrayJObject((10), JClass("JDouble"))
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, (-5.31449494878056))

# Test 2296
# --- translated method: test2296 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-514.2)
doubleArray0[1] = (-1956.878)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, 1.0E-12)
realMatrix1 = eigenDecompositionImpl0.getD()
openMapRealVector1 = openMapRealVector0.mapCbrt()
openMapRealVector2 = openMapRealVector0.append(doubleArray0)
realMatrix2 = eigenDecompositionImpl0.getVT()
doubleArray1 = eigenDecompositionImpl0.getRealEigenvalues()
double0 = eigenDecompositionImpl0.getDeterminant()
doubleArray2 = eigenDecompositionImpl0.getImagEigenvalues()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray2, doubleArray0, (-514.2))

# Test 1613
# --- translated method: test1613 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-514.2)
doubleArray0[1] = (-1956.878)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, 1.0E-12)
realMatrix1 = eigenDecompositionImpl0.getD()
openMapRealVector1 = openMapRealVector0.mapCbrt()
realMatrix2 = eigenDecompositionImpl0.getVT()
openMapRealVector2 = openMapRealVector0.append(doubleArray0)
realMatrix3 = eigenDecompositionImpl0.getVT()
doubleArray1 = eigenDecompositionImpl0.getRealEigenvalues()
double0 = eigenDecompositionImpl0.getDeterminant()
doubleArray2 = eigenDecompositionImpl0.getImagEigenvalues()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray2, doubleArray0, (-514.2))

# Test 2688
# --- translated method: test2688 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1129.4964588791))
arrayRealVector0 = ArrayRealVector(doubleArray0, doubleArray0)
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
openMapRealVector1 = OpenMapRealVector(arrayRealVector1)
openMapRealVector2 = openMapRealVector1.mapCbrt()
openMapRealVector1.set((-1956.878))
array2DRowRealMatrix0 = Array2DRowRealMatrix()
openMapRealVector3 = openMapRealVector1.append(doubleArray0)
realMatrix1 = eigenDecompositionImpl0.getVT()
doubleArray1 = eigenDecompositionImpl0.getRealEigenvalues()
double0 = eigenDecompositionImpl0.getDeterminant()
doubleArray2 = JArrayJObject((0), JClass("JDouble"))
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray2, doubleArray1, (-1956.878))

# Test 2598
# --- translated method: test2598_dup1 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, 0.5)
realMatrix1 = eigenDecompositionImpl0.getD()
openMapRealVector1 = openMapRealVector0.mapCbrt()
eigenDecompositionImpl1 = EigenDecompositionImpl(realMatrix0, 1.0E-12)
realMatrix2 = eigenDecompositionImpl0.getVT()
openMapRealVector2 = openMapRealVector0.append(doubleArray0)
openMapRealVector3 = openMapRealVector0.mapAbs()
realMatrix3 = eigenDecompositionImpl0.getVT()
doubleArray1 = eigenDecompositionImpl0.getRealEigenvalues()
double0 = Double(1916.68370376)
doubleArray2 = eigenDecompositionImpl0.getImagEigenvalues()
eigenDecompositionImpl2 = None
eigenDecompositionImpl2 = EigenDecompositionImpl(realMatrix2, (-516.0842507))

# Test 2375
# --- translated method: test2375 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 0.5
openMapRealVector0 = OpenMapRealVector(doubleArray0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1115.476))
openMapRealVector1 = openMapRealVector0.mapCbrt()
array2DRowRealMatrix0 = Array2DRowRealMatrix()
openMapRealVector2 = openMapRealVector1.append(doubleArray0)
realMatrix1 = eigenDecompositionImpl0.getVT()
doubleArray1 = eigenDecompositionImpl0.getRealEigenvalues()
double0 = eigenDecompositionImpl0.getDeterminant()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray0, 0.5)

# Test 2357
# --- translated method: test2357 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = (-1594.914)
doubleArray0[1] = 0.0
doubleArray0[2] = (-194.9)
doubleArray0[3] = 0.0
doubleArray0[4] = (-2437.79911729)
doubleArray0[5] = 0.0
doubleArray0[6] = 0.0
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[0] = 0.0
doubleArray1[1] = 0.0
doubleArray1[2] = 0.0
doubleArray1[3] = 0.0
doubleArray1[4] = (-1541.54)
doubleArray1[5] = (-2316.45289)
doubleArray1[6] = (-1594.914)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, 0.0)

# Test 1540
# --- translated method: test1540 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = (-1594.914)
doubleArray0[1] = 0.0
doubleArray0[5] = (-194.9)
doubleArray0[3] = 0.0
doubleArray0[4] = (-2437.79911729)
doubleArray0[5] = (-194.9)
doubleArray0[6] = 0.0
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[0] = 0.0
doubleArray1[1] = 0.0
doubleArray1[2] = 0.0
doubleArray1[3] = 0.0
doubleArray1[4] = (-1541.54)
doubleArray1[5] = (-2316.45289)
doubleArray1[6] = (-1594.914)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, 0.0)

# Test 2614
# --- translated method: test2614 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[1] = 393.89634441
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[0] = (-2686.7112328)
doubleArray1[1] = 393.89634441
doubleArray1[3] = 1093.558555163547
doubleArray1[4] = 1093.558555163547
doubleArray1[5] = 1093.558555163547
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, (-485.654))
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray0, 2400.580747141607)

# Test 2770
# --- translated method: test2770 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, 0.5)
realMatrix1 = eigenDecompositionImpl0.getD()
openMapRealVector1 = openMapRealVector0.mapCbrt()
eigenDecompositionImpl1 = EigenDecompositionImpl(realMatrix1, (-5.681161045095669))
realMatrix2 = eigenDecompositionImpl1.getVT()
openMapRealVector2 = openMapRealVector1.append(doubleArray0)
realMatrix3 = eigenDecompositionImpl1.getVT()
double0 = Double(1.0E-12)
doubleArray1 = eigenDecompositionImpl0.getImagEigenvalues()
eigenDecompositionImpl2 = None
eigenDecompositionImpl2 = EigenDecompositionImpl(realMatrix2, JDouble(double0))

# Test 2322
# --- translated method: test2322 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[1] = 393.89634441
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[0] = (-2686.7112328)
doubleArray1[1] = 393.89634441
doubleArray1[3] = 1093.558555163547
doubleArray1[4] = 1093.558555163547
doubleArray1[5] = (-3343.573)
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray1, (-485.654))

# Test 2435
# --- translated method: test2435 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, 0.5)
realMatrix1 = eigenDecompositionImpl0.getD()
openMapRealVector1 = openMapRealVector0.mapCbrt()
eigenDecompositionImpl1 = EigenDecompositionImpl(realMatrix1, (-5.681161045095669))
realMatrix2 = eigenDecompositionImpl1.getVT()
openMapRealVector2 = openMapRealVector1.append(doubleArray0)
realMatrix3 = eigenDecompositionImpl1.getVT()
doubleArray1 = eigenDecompositionImpl0.getRealEigenvalues()
double0 = Double(1.0E-12)
doubleArray2 = eigenDecompositionImpl0.getImagEigenvalues()
eigenDecompositionImpl2 = None
eigenDecompositionImpl2 = EigenDecompositionImpl(realMatrix2, 1.0E-12)

# Test 16
# --- translated method: test16 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 0.5
doubleArray0[2] = 2157.6317228024527
doubleArray0[3] = (-1183.90962939549)
doubleArray0[4] = 152.79940428362815
doubleArray0[5] = 124.5396387955455
doubleArray0[6] = 2279.45282029
doubleArray0[7] = 0.563
doubleArray0[8] = 201.5314344
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, 152.79940428362815)

# Test 561
# --- translated method: test561 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, Double.POSITIVE_INFINITY)

# Test 2
# --- translated method: test2_dup2 ---
doubleArray0 = JArrayJObject((0), JClass("JDouble"))
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, 1410.23093090743)

# Test 2727
# --- translated method: test2727 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))[1]
array2DRowRealMatrix0 = Array2DRowRealMatrix(doubleArray0, False)
eigenDecompositionImpl0 = EigenDecompositionImpl(array2DRowRealMatrix0, 1.232595164407831E-28)
realMatrix0 = array2DRowRealMatrix0.scalarAdd((-137.205))
realMatrix1 = eigenDecompositionImpl0.getD()
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = 1.232595164407831E-28
doubleArray1[1] = 0.09596370314284286
doubleArray1[2] = (-1597.627862471819)
doubleArray1[3] = 1.232595164407831E-28
doubleArray1[4] = 0.09596370314284286
doubleArray1[5] = 0.09596370314284286
doubleArray2 = JArrayJObject((3), JClass("JDouble"))
doubleArray2[0] = (-1597.627862471819)
doubleArray2[1] = 0.09596370314284286
doubleArray2[2] = (-1597.627862471819)
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray2, 0.09596370314284286)

# Test 2174
# --- translated method: test2174 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))[0]
doubleArray1 = JArrayJObject((8), JClass("JDouble"))
doubleArray1[0] = 0.5
doubleArray1[1] = 2345.1593954426
doubleArray1[2] = Double.NaN
doubleArray1[4] = 0.0
doubleArray1[5] = 0.0
doubleArray1[6] = (-735.455285133)
doubleArray1[7] = (-1250.0)
doubleArray0[0] = doubleArray1
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
doubleArray2[0] = 0.0
doubleArray2[1] = Double.NaN
doubleArray2[2] = (-1079.8234486939)
doubleArray2[3] = Double.NaN
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray1, doubleArray2, Double.NaN)

# Test 240
# --- translated method: test240 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))[0]
doubleArray1 = JArrayJObject((8), JClass("JDouble"))
doubleArray1[0] = 0.5
doubleArray1[1] = 2345.1593954426
doubleArray1[2] = Double.NaN
doubleArray1[4] = 0.0
doubleArray1[5] = 0.0
doubleArray1[6] = (-735.455285133)
doubleArray1[7] = (-1250.0)
doubleArray0[0] = doubleArray1
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
doubleArray2[0] = 0.0
doubleArray2[1] = Double.NaN
doubleArray2[2] = (-1079.8234486939)
doubleArray2[3] = Double.NaN
doubleArray2[4] = 2345.1593954426
doubleArray2[5] = Double.NaN
doubleArray2[6] = Double.NaN
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray1, doubleArray2, 0.0)

# Test 2320
# --- translated method: test2320 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))[0]
doubleArray1 = JArrayJObject((8), JClass("JDouble"))
doubleArray1[1] = 2345.1593954426
doubleArray1[5] = 0.0
doubleArray1[6] = (-735.455285133)
doubleArray1[7] = (-1250.0)
doubleArray0[0] = doubleArray1
doubleArray2 = JArrayJObject((7), JClass("JDouble"))
doubleArray2[0] = 0.0
doubleArray2[1] = Double.NaN
doubleArray2[2] = 2345.1593954426
doubleArray2[3] = Double.NaN
doubleArray2[4] = 2345.1593954426
doubleArray2[5] = Double.NaN
doubleArray2[6] = Double.NaN
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray1, doubleArray2, 0.0)

# Test 4
# --- translated method: test4_dup1 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 1.0E-12
doubleArray0[2] = 2158.92928527
doubleArray0[3] = 0.0
doubleArray0[4] = 2392.2083371486
doubleArray0[5] = 1886.472172134914
doubleArray0[6] = 0.0
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, 0.0)

# Test 159
# --- translated method: test159 ---
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(doubleArray0, doubleArray0, 6.283185307179586)

# Test 3276
# --- translated method: test3276 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, 22.552432937547565)
realMatrix1 = eigenDecompositionImpl0.getVT()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(realMatrix1, 177.09)

# Test 3240
# --- translated method: test3240 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1719.3))
realMatrix1 = eigenDecompositionImpl0.getVT()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(realMatrix1, 1288.9547291863214)

# Test 2960
# --- translated method: test2960 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
double0 = (-1719.3)
doubleArray0[0] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1719.3))
realMatrix1 = eigenDecompositionImpl0.getVT()
double1 = 1288.9547291863214
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(realMatrix1, 1288.9547291863214)

# Test 2822
# --- translated method: test2822 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
double0 = (-1719.3)
doubleArray0[0] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1719.3))
realMatrix1 = eigenDecompositionImpl0.getVT()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(realMatrix1, 1288.9547291863214)

# Test 2754
# --- translated method: test2754 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = (-1718.0049508091065)
doubleArray1 = JArrayJObject((20), JClass("JDouble"))
doubleArray1[0] = (-1718.0049508091065)
doubleArray1[1] = (-1718.0049508091065)
doubleArray1[2] = (-7388008.839933731)
doubleArray1[4] = (-1718.0049508091065)
arrayRealVector0 = ArrayRealVector(doubleArray1)
realVector0 = arrayRealVector0.mapFloor()
realMatrix0 = arrayRealVector0.outerProduct(doubleArray1)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1718.0049508091065))
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray0, doubleArray0, (-2934.205026))

# Test 3212
# --- translated method: test3212 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = (-1719.3)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = (-1719.3)
doubleArray1[1] = (-1719.3)
doubleArray1[2] = (-7388008.839933731)
doubleArray1[4] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray1)
realVector0 = arrayRealVector0.mapFloor()
realMatrix0 = arrayRealVector0.outerProduct(doubleArray1)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, Double.NEGATIVE_INFINITY)
realMatrix1 = eigenDecompositionImpl0.getVT()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray1, (-1719.3))

# Test 3213
# --- translated method: test3213 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, Double.NEGATIVE_INFINITY)

# Test 3438
# --- translated method: test3438 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1719.3))
realMatrix1 = eigenDecompositionImpl0.getVT()
realMatrix2 = eigenDecompositionImpl0.getVT()
realMatrix3 = eigenDecompositionImpl0.getD()
realMatrix4 = eigenDecompositionImpl0.getD()
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = (-1719.3)
doubleArray1[1] = (-1719.3)
doubleArray0[3] = (-1719.3)
doubleArray1[3] = (-1719.3)
doubleArray1[4] = (-1719.3)
boolean0 = (JObject(realMatrix0, JClass("org.apache.commons.math.linear.AbstractRealMatrix"))).isSquare()
doubleArray1[5] = (-164.71995467679355)
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray0, (-1058.02781164311))
realMatrix5 = eigenDecompositionImpl1.getV()
realMatrix6 = eigenDecompositionImpl0.getD()
array2DRowRealMatrix0 = Array2DRowRealMatrix()
doubleArray2 = JArrayJObject((3), JClass("JDouble"))[8]
doubleArray2[0] = doubleArray1
doubleArray2[1] = doubleArray1
doubleArray2[2] = doubleArray1
realMatrix7 = eigenDecompositionImpl0.getD()
blockRealMatrix0 = BlockRealMatrix(doubleArray2)
eigenDecompositionImpl2 = None
eigenDecompositionImpl2 = EigenDecompositionImpl(doubleArray0, doubleArray1, 2171.9959)

# Test 3160
# --- translated method: test3160 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
double0 = (-1719.3)
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = (-1719.3)
doubleArray1[1] = (-1719.3)
doubleArray1[2] = (-1719.3)
doubleArray1[3] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray1)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray1)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1719.3))
doubleArray2 = JArrayJObject((2), JClass("JDouble"))[1]
doubleArray2[0] = doubleArray0
doubleArray2[1] = doubleArray0
blockRealMatrix0 = BlockRealMatrix(doubleArray2)
double1 = (-216.5758)
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(blockRealMatrix0, (-216.5758))

# Test 2483
# --- translated method: test2483 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1719.3))
realMatrix1 = eigenDecompositionImpl0.getVT()
realMatrix2 = eigenDecompositionImpl0.getVT()
realMatrix3 = eigenDecompositionImpl0.getD()
realMatrix4 = eigenDecompositionImpl0.getD()
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = (-1719.3)
doubleArray1[1] = (-1719.3)
doubleArray1[2] = (-1719.3)
doubleArray1[3] = (-1719.3)
doubleArray1[4] = (-1719.3)
doubleArray1[5] = (-164.71995467679355)
double0 = (-1058.02781164311)
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray0, (-1058.02781164311))

# Test 2498
# --- translated method: test2498 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = None
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, Double.NEGATIVE_INFINITY)

# Test 3372
# --- translated method: test3372 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = (-1719.3)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = (-1719.3)
doubleArray1[1] = (-1719.3)
doubleArray1[2] = (-7388008.839933731)
arrayRealVector0 = ArrayRealVector(doubleArray1)
realVector0 = arrayRealVector0.mapFloor()
realMatrix0 = arrayRealVector0.outerProduct(doubleArray1)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, Double.NEGATIVE_INFINITY)
realMatrix1 = eigenDecompositionImpl0.getVT()
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray1, (-7388008.839933731))

# Test 3033
# --- translated method: test3033 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray0)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1719.3))
realMatrix1 = eigenDecompositionImpl0.getVT()
realMatrix2 = eigenDecompositionImpl0.getVT()
realMatrix3 = eigenDecompositionImpl0.getD()
realMatrix4 = eigenDecompositionImpl0.getD()
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = (-1719.3)
doubleArray1[1] = (-1719.3)
doubleArray0[3] = (-1719.3)
doubleArray1[3] = (-1719.3)
doubleArray1[4] = (-1719.3)
doubleArray1[5] = (-164.71995467679355)
eigenDecompositionImpl1 = EigenDecompositionImpl(doubleArray1, doubleArray0, (-1058.02781164311))
realMatrix5 = eigenDecompositionImpl1.getV()
realMatrix6 = eigenDecompositionImpl0.getD()
array2DRowRealMatrix0 = Array2DRowRealMatrix()
doubleArray2 = JArrayJObject((3), JClass("JDouble"))[8]
doubleArray2[0] = doubleArray1
doubleArray2[1] = doubleArray1
doubleArray2[2] = doubleArray1
blockRealMatrix0 = BlockRealMatrix(doubleArray2)
eigenDecompositionImpl2 = None
eigenDecompositionImpl2 = EigenDecompositionImpl(doubleArray0, doubleArray1, 2171.9959)

# Test 2147
# --- translated method: test2147 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray1 = JArrayJObject((4), JClass("JDouble"))
doubleArray1[0] = (-1719.3)
doubleArray1[1] = (-1719.3)
doubleArray1[2] = (-1719.3)
doubleArray1[3] = (-1719.3)
arrayRealVector0 = ArrayRealVector(doubleArray1)
realMatrix0 = arrayRealVector0.outerProduct(doubleArray1)
eigenDecompositionImpl0 = EigenDecompositionImpl(realMatrix0, (-1719.3))
doubleArray2 = JArrayJObject((2), JClass("JDouble"))[1]
doubleArray2[0] = doubleArray0
doubleArray2[1] = doubleArray0
blockRealMatrix0 = BlockRealMatrix(doubleArray2)
eigenDecompositionImpl1 = None
eigenDecompositionImpl1 = EigenDecompositionImpl(blockRealMatrix0, (-216.5758))
