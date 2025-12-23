# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Chart_1\PassingTests.java

from java.awt import BasicStroke
from java.awt import Color
from java.awt import Component
from java.awt import Graphics2D
from java.awt import Paint
from java.awt import Point
from java.awt import Rectangle
from java.awt import RenderingHints
from java.awt import ScrollPane
from java.awt import Shape
from java.awt import Stroke
from java.awt import SystemColor
from java.awt.geom import AffineTransform
from java.awt.geom import GeneralPath
from java.awt.geom import Point2D
from java.awt.image import AffineTransformOp
from java.awt.image import BufferedImage
from java.awt.image import IndexColorModel
from java.awt.image import Kernel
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
from java.sql import Connection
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
from java.util import Date
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import LinkedList
from java.util import List
from java.util import Locale
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from java.util import Vector
from javax.swing import JLayeredPane
from javax.swing import JPasswordField
from javax.swing import JProgressBar
from javax.swing import JTable
from javax.swing.border import AbstractBorder
from javax.swing.border import Border
from javax.swing.border import CompoundBorder
from org.jfree.chart import BufferedImageRenderingSource
from org.jfree.chart import ChartRenderingInfo
from org.jfree.chart import JFreeChart
from org.jfree.chart import LegendItem
from org.jfree.chart import LegendItemCollection
from org.jfree.chart import PolarChartPanel
from org.jfree.chart.annotations import CategoryAnnotation
from org.jfree.chart.annotations import CategoryLineAnnotation
from org.jfree.chart.annotations import CategoryTextAnnotation
from org.jfree.chart.axis import CategoryAnchor
from org.jfree.chart.axis import CategoryAxis
from org.jfree.chart.axis import CategoryAxis3D
from org.jfree.chart.axis import CyclicNumberAxis
from org.jfree.chart.axis import DateAxis
from org.jfree.chart.axis import ExtendedCategoryAxis
from org.jfree.chart.axis import LogAxis
from org.jfree.chart.axis import LogarithmicAxis
from org.jfree.chart.axis import ModuloAxis
from org.jfree.chart.axis import NumberAxis
from org.jfree.chart.axis import NumberAxis3D
from org.jfree.chart.axis import NumberTickUnit
from org.jfree.chart.axis import PeriodAxis
from org.jfree.chart.axis import SegmentedTimeline
from org.jfree.chart.axis import SubCategoryAxis
from org.jfree.chart.axis import ValueAxis
from org.jfree.chart.entity import EntityCollection
from org.jfree.chart.entity import StandardEntityCollection
from org.jfree.chart.event import AnnotationChangeListener
from org.jfree.chart.event import ChartChangeEventType
from org.jfree.chart.event import RendererChangeEvent
from org.jfree.chart.labels import CategoryItemLabelGenerator
from org.jfree.chart.labels import CategorySeriesLabelGenerator
from org.jfree.chart.labels import CategoryToolTipGenerator
from org.jfree.chart.labels import StandardCategorySeriesLabelGenerator
from org.jfree.chart.labels import StandardCategoryToolTipGenerator
from org.jfree.chart.plot import CategoryPlot
from org.jfree.chart.plot import CombinedDomainCategoryPlot
from org.jfree.chart.plot import CombinedRangeCategoryPlot
from org.jfree.chart.plot import DrawingSupplier
from org.jfree.chart.plot import IntervalMarker
from org.jfree.chart.plot import MeterPlot
from org.jfree.chart.plot import MultiplePiePlot
from org.jfree.chart.plot import Plot
from org.jfree.chart.plot import PlotOrientation
from org.jfree.chart.plot import PlotRenderingInfo
from org.jfree.chart.plot import WaferMapPlot
from org.jfree.chart.renderer import AbstractRenderer
from org.jfree.chart.renderer import WaferMapRenderer
from org.jfree.chart.renderer.category import AreaRenderer
from org.jfree.chart.renderer.category import BarRenderer
from org.jfree.chart.renderer.category import BarRenderer3D
from org.jfree.chart.renderer.category import BoxAndWhiskerRenderer
from org.jfree.chart.renderer.category import CategoryItemRendererState
from org.jfree.chart.renderer.category import CategoryStepRenderer
from org.jfree.chart.renderer.category import DefaultCategoryItemRenderer
from org.jfree.chart.renderer.category import GanttRenderer
from org.jfree.chart.renderer.category import GroupedStackedBarRenderer
from org.jfree.chart.renderer.category import IntervalBarRenderer
from org.jfree.chart.renderer.category import LayeredBarRenderer
from org.jfree.chart.renderer.category import LevelRenderer
from org.jfree.chart.renderer.category import LineAndShapeRenderer
from org.jfree.chart.renderer.category import LineRenderer3D
from org.jfree.chart.renderer.category import MinMaxCategoryRenderer
from org.jfree.chart.renderer.category import ScatterRenderer
from org.jfree.chart.renderer.category import StackedAreaRenderer
from org.jfree.chart.renderer.category import StackedBarRenderer
from org.jfree.chart.renderer.category import StackedBarRenderer3D
from org.jfree.chart.renderer.category import StatisticalBarRenderer
from org.jfree.chart.renderer.category import StatisticalLineAndShapeRenderer
from org.jfree.chart.renderer.category import WaterfallBarRenderer
from org.jfree.chart.renderer.xy import XYBoxAndWhiskerRenderer
from org.jfree.chart.text import TextBlock
from org.jfree.chart.text import TextBox
from org.jfree.chart.urls import CategoryURLGenerator
from org.jfree.chart.urls import StandardCategoryURLGenerator
from org.jfree.chart.util import GradientPaintTransformer
from org.jfree.chart.util import Layer
from org.jfree.chart.util import LengthAdjustmentType
from org.jfree.chart.util import RectangleAnchor
from org.jfree.chart.util import RectangleInsets
from org.jfree.chart.util import StandardGradientPaintTransformer
from org.jfree.data import Range
from org.jfree.data.category import CategoryDataset
from org.jfree.data.category import DefaultCategoryDataset
from org.jfree.data.category import DefaultIntervalCategoryDataset
from org.jfree.data.gantt import TaskSeriesCollection
from org.jfree.data.general import DefaultValueDataset
from org.jfree.data.jdbc import JDBCCategoryDataset
from org.jfree.data.jdbc import JDBCXYDataset
from org.jfree.data.statistics import DefaultMultiValueCategoryDataset
from org.jfree.data.statistics import DefaultStatisticalCategoryDataset
from org.jfree.data.time import Day
from org.jfree.data.time import FixedMillisecond
from org.jfree.data.time import Hour
from org.jfree.data.time import Millisecond
from org.jfree.data.time import Minute
from org.jfree.data.time import Month
from org.jfree.data.time import Quarter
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

# Test 25299
# --- translated method: test25299 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24889
# --- translated method: test24889 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(428)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24375
# --- translated method: test24375 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(250)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24221
# --- translated method: test24221 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(428)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()

# Test 23022
# --- translated method: test23022 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()

# Test 20192
# --- translated method: test20192 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()

# Test 5783
# --- translated method: test5783 ---
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems()

# Test 27233
# --- translated method: test27233 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()

# Test 6
# --- translated method: test6 ---
boolean0 = True
stackedBarRenderer0 = StackedBarRenderer(True)
intervalMarker0 = IntervalMarker(3.0, (-73.4514), stackedBarRenderer0.DEFAULT_VALUE_LABEL_PAINT)
gradientPaintTransformer0 = intervalMarker0.getGradientPaintTransformer()
stackedBarRenderer0.setGradientPaintTransformer(JObject(None, JClass("org.jfree.chart.util.GradientPaintTransformer")))
categorySeriesLabelGenerator0 = stackedBarRenderer0.getLegendItemToolTipGenerator()
stackedBarRenderer0.setLegendItemToolTipGenerator(JObject(None, JClass("org.jfree.chart.labels.CategorySeriesLabelGenerator")))
stackedBarRenderer0.removeAnnotations()
defaultCategoryItemRenderer0 = DefaultCategoryItemRenderer()
boolean1 = defaultCategoryItemRenderer0.getSeriesVisibleInLegend(629)
defaultCategoryItemRenderer0.setSeriesLinesVisible(0, JObject(None, JClass("java.lang.Boolean")))
defaultCategoryItemRenderer0.setUseOutlinePaint(True)
legendItemCollection0 = defaultCategoryItemRenderer0.getLegendItems()

# Test 12487
# --- translated method: test12487 ---
ganttRenderer0 = GanttRenderer()
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
extendedCategoryAxis0 = ExtendedCategoryAxis("")
cyclicNumberAxis0 = CyclicNumberAxis(0.05, 3.0, "Not implemented.")
categoryPlot0 = CategoryPlot(defaultStatisticalCategoryDataset0, extendedCategoryAxis0, cyclicNumberAxis0, boxAndWhiskerRenderer0)
legendItemCollection0 = boxAndWhiskerRenderer0.getLegendItems()

# Test 21546
# --- translated method: test21546 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = BarRenderer.getDefaultShadowsVisible()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original()
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
string0 = "E"
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.CANADA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()

# Test 20236
# --- translated method: test20236 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = FileSystemHandling.createFolder(JObject(None, JClass("java.io.File")))
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original()
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.CANADA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()

# Test 6320
# --- translated method: test6320 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()

# Test 4257
# --- translated method: test4257 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems_original()
int0 = 0
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryTextAnnotation0 = CategoryTextAnnotation("|2x!Mc^eyr09jX]", statisticalBarRenderer0.ZERO, 0.0)
boolean0 = statisticalBarRenderer0.removeAnnotation(categoryTextAnnotation0)
doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(0.0, 8.0, 8.0)
legendItemCollection1 = lineRenderer3D0.getLegendItems()

# Test 4160
# --- translated method: test4160 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems_original()
int0 = 0
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, JDouble(lineRenderer3D0.ZERO), 0.0)
legendItemCollection1 = lineRenderer3D0.getLegendItems()

# Test 4157
# --- translated method: test4157 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems_original()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, JDouble(lineRenderer3D0.ZERO), 0.0)
legendItemCollection1 = lineRenderer3D0.getLegendItems()

# Test 4104
# --- translated method: test4104 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems_original()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
statisticalBarRenderer0.clearSeriesPaints(False)
categoryTextAnnotation0 = CategoryTextAnnotation("Base item URL generator not cloneable.", "Base item URL generator not cloneable.", 1282.77)
boolean0 = statisticalBarRenderer0.removeAnnotation(categoryTextAnnotation0)
doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, JDouble(lineRenderer3D0.ZERO), 0.0)
legendItemCollection1 = lineRenderer3D0.getLegendItems()

# Test 4042
# --- translated method: test4042 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems_original()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(False)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(1, 5)
statisticalBarRenderer0 = StatisticalBarRenderer()
doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(JDouble(scatterRenderer0.ZERO), (-1990.5090778), (-1970.7161078))
legendItemCollection1 = lineRenderer3D0.getLegendItems()

# Test 3974
# --- translated method: test3974 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems_original()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, JDouble(lineRenderer3D0.ZERO), 0.0)
legendItemCollection1 = lineRenderer3D0.getLegendItems()
doubleArray1 = statisticalBarRenderer0.calculateBarL0L1(0.0, JDouble(lineRenderer3D0.ZERO), 1446.9359)
legendItemCollection2 = lineRenderer3D0.getLegendItems()

# Test 3845
# --- translated method: test3845 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems_original()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(False)
layeredBarRenderer0 = LayeredBarRenderer()
layeredBarRenderer0.setSeriesBarWidth(0, 292.5277)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(1, 5)
statisticalBarRenderer0 = StatisticalBarRenderer()
doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(JDouble(scatterRenderer0.ZERO), (-1990.5090778), (-1970.7161078))
legendItemCollection1 = lineRenderer3D0.getLegendItems()

# Test 3575
# --- translated method: test3575 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems_original()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
statisticalBarRenderer0.clearSeriesPaints(False)
categoryTextAnnotation0 = CategoryTextAnnotation("Base item URL generator not cloneable.", "Base item URL generator not cloneable.", 1282.77)
boolean0 = statisticalBarRenderer0.removeAnnotation(categoryTextAnnotation0)
doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, JDouble(lineRenderer3D0.ZERO), 0.0)
legendItemCollection1 = lineRenderer3D0.getLegendItems()

# Test 3373
# --- translated method: test3373 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems_original()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, JDouble(lineRenderer3D0.ZERO), 0.0)
legendItemCollection1 = lineRenderer3D0.getLegendItems()

# Test 6430
# --- translated method: test6430 ---
barRenderer0 = BarRenderer()
waterfallBarRenderer0 = WaterfallBarRenderer(barRenderer0.DEFAULT_OUTLINE_PAINT, barRenderer0.DEFAULT_OUTLINE_PAINT, barRenderer0.DEFAULT_VALUE_LABEL_PAINT, barRenderer0.DEFAULT_OUTLINE_PAINT)
object0 = waterfallBarRenderer0.clone()
jProgressBar0 = JProgressBar((-6), (-6))
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
lineRenderer3D0 = LineRenderer3D()
lineRenderer3D0.setSeriesShapesFilled(87, JObject(None, JClass("java.lang.Boolean")))
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
categoryAxis3D0 = CategoryAxis3D()
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, JObject(None, JClass("org.jfree.chart.axis.ValueAxis")), barRenderer0)
jFreeChart0 = JFreeChart("`LxLJe", categoryPlot0)
bufferedImage0 = jFreeChart0.createBufferedImage(87, 87)
bufferedImageRenderingSource0 = BufferedImageRenderingSource(bufferedImage0)
graphics2D0 = bufferedImageRenderingSource0.createGraphics2D()
plotOrientation0 = PlotOrientation.HORIZONTAL
compoundBorder0 = CompoundBorder()
rectangle0 = AbstractBorder.getInteriorRectangle(JObject(jProgressBar0, JClass("java.awt.Component")), JObject(compoundBorder0, JClass("javax.swing.border.Border")), 15, 10, 4, (-3511))
lengthAdjustmentType0 = LengthAdjustmentType.NO_CHANGE
rectangleAnchor0 = RectangleAnchor.CENTER
point2D0 = waterfallBarRenderer0.calculateRangeMarkerTextAnchorPoint(graphics2D0, plotOrientation0, rectangle0, rectangle0, categoryPlot0.DEFAULT_INSETS, lengthAdjustmentType0, rectangleAnchor0)
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()

# Test 12521
# --- translated method: test12521 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer(False, False)
statisticalLineAndShapeRenderer0.setUseOutlinePaint(False)
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems_original()
subCategoryAxis0 = SubCategoryAxis("")
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
categoryPlot0 = CategoryPlot(defaultStatisticalCategoryDataset0, subCategoryAxis0, JObject(None, JClass("org.jfree.chart.axis.ValueAxis")), minMaxCategoryRenderer0)
minMaxCategoryRenderer0.setPlot(categoryPlot0)
legendItemCollection1 = minMaxCategoryRenderer0.getLegendItems()

# Test 12328
# --- translated method: test12328 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer(False, False)
statisticalLineAndShapeRenderer0.setUseOutlinePaint(False)
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems_original()
subCategoryAxis0 = SubCategoryAxis("")
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
valueAxis0 = None
categoryPlot0 = CategoryPlot(defaultStatisticalCategoryDataset0, subCategoryAxis0, JObject(None, JClass("org.jfree.chart.axis.ValueAxis")), minMaxCategoryRenderer0)
minMaxCategoryRenderer0.setPlot(categoryPlot0)
legendItemCollection1 = minMaxCategoryRenderer0.getLegendItems()

# Test 7398
# --- translated method: test7398 ---
boolean0 = FileSystemHandling.setPermissions(JObject(None, JClass("java.io.File")), True, True, False)
stackedBarRenderer3D0 = StackedBarRenderer3D()
legendItemCollection0 = stackedBarRenderer3D0.getLegendItems()
