// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.awt.BasicStroke;
import java.awt.Color;
import java.awt.Component;
import java.awt.Graphics2D;
import java.awt.Paint;
import java.awt.Point;
import java.awt.Rectangle;
import java.awt.RenderingHints;
import java.awt.ScrollPane;
import java.awt.Shape;
import java.awt.Stroke;
import java.awt.SystemColor;
import java.awt.geom.AffineTransform;
import java.awt.geom.GeneralPath;
import java.awt.geom.Point2D;
import java.awt.image.AffineTransformOp;
import java.awt.image.BufferedImage;
import java.awt.image.IndexColorModel;
import java.awt.image.Kernel;
import java.lang.System;
import java.sql.Connection;
import java.text.DateFormat;
import java.util.ArrayDeque;
import java.util.Date;
import java.util.Locale;
import java.util.SimpleTimeZone;
import java.util.TimeZone;
import java.util.Vector;
import javax.swing.JLayeredPane;
import javax.swing.JPasswordField;
import javax.swing.JProgressBar;
import javax.swing.JTable;
import javax.swing.border.AbstractBorder;
import javax.swing.border.Border;
import javax.swing.border.CompoundBorder;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.evosuite.runtime.mock.java.util.MockDate;
import org.evosuite.runtime.testdata.EvoSuiteFile;
import org.evosuite.runtime.testdata.EvoSuiteURL;
import org.evosuite.runtime.testdata.FileSystemHandling;
import org.evosuite.runtime.testdata.NetworkHandling;
import org.jfree.chart.BufferedImageRenderingSource;
import org.jfree.chart.ChartRenderingInfo;
import org.jfree.chart.JFreeChart;
import org.jfree.chart.LegendItem;
import org.jfree.chart.LegendItemCollection;
import org.jfree.chart.PolarChartPanel;
import org.jfree.chart.annotations.CategoryAnnotation;
import org.jfree.chart.annotations.CategoryLineAnnotation;
import org.jfree.chart.annotations.CategoryTextAnnotation;
import org.jfree.chart.axis.CategoryAnchor;
import org.jfree.chart.axis.CategoryAxis3D;
import org.jfree.chart.axis.CategoryAxis;
import org.jfree.chart.axis.CyclicNumberAxis;
import org.jfree.chart.axis.DateAxis;
import org.jfree.chart.axis.ExtendedCategoryAxis;
import org.jfree.chart.axis.LogAxis;
import org.jfree.chart.axis.LogarithmicAxis;
import org.jfree.chart.axis.ModuloAxis;
import org.jfree.chart.axis.NumberAxis3D;
import org.jfree.chart.axis.NumberAxis;
import org.jfree.chart.axis.NumberTickUnit;
import org.jfree.chart.axis.PeriodAxis;
import org.jfree.chart.axis.SegmentedTimeline;
import org.jfree.chart.axis.SubCategoryAxis;
import org.jfree.chart.axis.ValueAxis;
import org.jfree.chart.entity.EntityCollection;
import org.jfree.chart.entity.StandardEntityCollection;
import org.jfree.chart.event.AnnotationChangeListener;
import org.jfree.chart.event.ChartChangeEventType;
import org.jfree.chart.event.RendererChangeEvent;
import org.jfree.chart.labels.CategoryItemLabelGenerator;
import org.jfree.chart.labels.CategorySeriesLabelGenerator;
import org.jfree.chart.labels.CategoryToolTipGenerator;
import org.jfree.chart.labels.StandardCategorySeriesLabelGenerator;
import org.jfree.chart.labels.StandardCategoryToolTipGenerator;
import org.jfree.chart.plot.CategoryPlot;
import org.jfree.chart.plot.CombinedDomainCategoryPlot;
import org.jfree.chart.plot.CombinedRangeCategoryPlot;
import org.jfree.chart.plot.DrawingSupplier;
import org.jfree.chart.plot.IntervalMarker;
import org.jfree.chart.plot.MeterPlot;
import org.jfree.chart.plot.MultiplePiePlot;
import org.jfree.chart.plot.Plot;
import org.jfree.chart.plot.PlotOrientation;
import org.jfree.chart.plot.PlotRenderingInfo;
import org.jfree.chart.plot.WaferMapPlot;
import org.jfree.chart.renderer.AbstractRenderer;
import org.jfree.chart.renderer.WaferMapRenderer;
import org.jfree.chart.renderer.category.AreaRenderer;
import org.jfree.chart.renderer.category.BarRenderer3D;
import org.jfree.chart.renderer.category.BarRenderer;
import org.jfree.chart.renderer.category.BoxAndWhiskerRenderer;
import org.jfree.chart.renderer.category.CategoryItemRendererState;
import org.jfree.chart.renderer.category.CategoryStepRenderer;
import org.jfree.chart.renderer.category.DefaultCategoryItemRenderer;
import org.jfree.chart.renderer.category.GanttRenderer;
import org.jfree.chart.renderer.category.GroupedStackedBarRenderer;
import org.jfree.chart.renderer.category.IntervalBarRenderer;
import org.jfree.chart.renderer.category.LayeredBarRenderer;
import org.jfree.chart.renderer.category.LevelRenderer;
import org.jfree.chart.renderer.category.LineAndShapeRenderer;
import org.jfree.chart.renderer.category.LineRenderer3D;
import org.jfree.chart.renderer.category.MinMaxCategoryRenderer;
import org.jfree.chart.renderer.category.ScatterRenderer;
import org.jfree.chart.renderer.category.StackedAreaRenderer;
import org.jfree.chart.renderer.category.StackedBarRenderer3D;
import org.jfree.chart.renderer.category.StackedBarRenderer;
import org.jfree.chart.renderer.category.StatisticalBarRenderer;
import org.jfree.chart.renderer.category.StatisticalLineAndShapeRenderer;
import org.jfree.chart.renderer.category.WaterfallBarRenderer;
import org.jfree.chart.renderer.xy.XYBoxAndWhiskerRenderer;
import org.jfree.chart.text.TextBlock;
import org.jfree.chart.text.TextBox;
import org.jfree.chart.urls.CategoryURLGenerator;
import org.jfree.chart.urls.StandardCategoryURLGenerator;
import org.jfree.chart.util.GradientPaintTransformer;
import org.jfree.chart.util.Layer;
import org.jfree.chart.util.LengthAdjustmentType;
import org.jfree.chart.util.RectangleAnchor;
import org.jfree.chart.util.RectangleInsets;
import org.jfree.chart.util.StandardGradientPaintTransformer;
import org.jfree.data.Range;
import org.jfree.data.category.CategoryDataset;
import org.jfree.data.category.DefaultCategoryDataset;
import org.jfree.data.category.DefaultIntervalCategoryDataset;
import org.jfree.data.gantt.TaskSeriesCollection;
import org.jfree.data.general.DefaultValueDataset;
import org.jfree.data.jdbc.JDBCCategoryDataset;
import org.jfree.data.jdbc.JDBCXYDataset;
import org.jfree.data.statistics.DefaultMultiValueCategoryDataset;
import org.jfree.data.statistics.DefaultStatisticalCategoryDataset;
import org.jfree.data.time.Millisecond;
import org.jfree.data.time.Quarter;
import org.jfree.data.time.Second;
import org.jfree.data.time.Week;
import org.jfree.data.time.Year;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test25279()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, true);
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte)17;
      byteArray0[1] = (byte)0;
      byteArray0[3] = (byte) (-55);
      boolean boolean0 = FileSystemHandling.appendDataToFile((EvoSuiteFile) null, byteArray0);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean1 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean2 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(243, "4^3");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("4^3");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      CategoryPlot categoryPlot1 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25272()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(243, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      Point point0 = new Point(6, (-785));
      LogAxis logAxis0 = new LogAxis("Null 'plot' argument.");
      NumberTickUnit numberTickUnit1 = logAxis0.getTickUnit();
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0);
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25269()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StandardCategoryURLGenerator standardCategoryURLGenerator0 = new StandardCategoryURLGenerator();
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(3178, (CategoryURLGenerator) standardCategoryURLGenerator0);
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalLineAndShapeRenderer0.getSeriesURLGenerator(1);
      statisticalBarRenderer0.setSeriesURLGenerator(394, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(394, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("xq_Ouc!uM]I6CX");
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, (CategoryAxis) null, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original();
      Object object0 = statisticalLineAndShapeRenderer0.clone();
      boolean boolean2 = statisticalBarRenderer1.equals(object0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setCompletePaint(categoryAxis0.DEFAULT_AXIS_LABEL_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25230()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(0.0, "R/6Ft");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis((String) null);
      categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_AXIS_LINE_STROKE);
      statisticalLineAndShapeRenderer0.clearSeriesStrokes(true);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer2.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      boolean boolean2 = ganttRenderer0.hasListener(categoryPlot0);
      ganttRenderer0.setCompletePaint(statisticalBarRenderer1.DEFAULT_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25227()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6);
      statisticalBarRenderer0.setSeriesURLGenerator(694, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) statisticalBarRenderer0.ZERO, "ItemLabelGenerator not cloneable.");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.valueToString((-1806.3111910271764));
      String string1 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("R/6Ft");
      cyclicNumberAxis0.setTickMarkOutsideLength(0.0F);
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      SystemColor systemColor0 = SystemColor.text;
      ganttRenderer0.setShadowPaint(systemColor0);
      ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25101()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getBaseURLGenerator();
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(3, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator1 = statisticalBarRenderer0.getSeriesURLGenerator((-1303));
      statisticalBarRenderer1.setSeriesURLGenerator(5, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(3.0, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("Null 'orientation' argument.");
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE);
      Millisecond millisecond0 = new Millisecond();
      PeriodAxis periodAxis0 = new PeriodAxis((String) null, millisecond0, millisecond0);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, periodAxis0, statisticalBarRenderer0);
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D();
      CategoryPlot categoryPlot1 = new CategoryPlot((CategoryDataset) null, categoryAxis3D0, periodAxis0, statisticalLineAndShapeRenderer0);
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24970()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer1.getSeriesURLGenerator(4);
      statisticalBarRenderer1.setSeriesURLGenerator(3, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(1.0, "ItemLabelGenerator not cloneable.");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("4+(9GVDlp~b7pXP,Lpq");
      categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_ADVANCE_LINE_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection2 = statisticalBarRenderer2.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setAutoPopulateSeriesFillPaint(false);
      ganttRenderer0.setCompletePaint(statisticalBarRenderer2.DEFAULT_VALUE_LABEL_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24939()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(0.0, "R/6Ft");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      boolean boolean2 = numberTickUnit0.equals((Object) null);
      String string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis((String) null);
      categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_AXIS_LINE_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer2.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setCompletePaint(statisticalBarRenderer1.DEFAULT_PAINT);
      ganttRenderer0.setEndPercent(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24936()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(243, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      Point point0 = new Point(6, (-785));
      LogAxis logAxis0 = new LogAxis("Null 'plot' argument.");
      NumberTickUnit numberTickUnit1 = logAxis0.getTickUnit();
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      XYBoxAndWhiskerRenderer xYBoxAndWhiskerRenderer0 = new XYBoxAndWhiskerRenderer();
      boolean boolean2 = categoryAxis0.hasListener(xYBoxAndWhiskerRenderer0);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0);
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24921()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      statisticalLineAndShapeRenderer0.setBaseLegendTextFont(statisticalBarRenderer0.DEFAULT_VALUE_LABEL_FONT);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean0 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(243, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      CategoryPlot categoryPlot1 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24886()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, true);
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte)17;
      byteArray0[1] = (byte)0;
      byteArray0[2] = (byte) (-36);
      byteArray0[3] = (byte) (-55);
      boolean boolean0 = FileSystemHandling.appendDataToFile((EvoSuiteFile) null, byteArray0);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean1 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean2 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(243, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      CategoryPlot categoryPlot1 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24875()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StandardCategoryURLGenerator standardCategoryURLGenerator0 = new StandardCategoryURLGenerator();
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(3178, (CategoryURLGenerator) standardCategoryURLGenerator0);
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalLineAndShapeRenderer0.getSeriesURLGenerator(1);
      statisticalBarRenderer0.setSeriesURLGenerator(394, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(394, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("xq_Ouc!uM]I6CX");
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, (CategoryAxis) null, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original();
      Object object0 = statisticalLineAndShapeRenderer0.clone();
      boolean boolean2 = statisticalBarRenderer1.equals(object0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      GanttRenderer ganttRenderer1 = new GanttRenderer();
      ganttRenderer1.setCompletePaint(categoryAxis0.DEFAULT_AXIS_LABEL_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24853()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StandardCategoryURLGenerator standardCategoryURLGenerator0 = new StandardCategoryURLGenerator();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalLineAndShapeRenderer0.getSeriesURLGenerator(1);
      statisticalBarRenderer0.setSeriesURLGenerator(394, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(394, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("xq_Ouc!uM]I6CX");
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, (CategoryAxis) null, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original();
      Object object0 = statisticalLineAndShapeRenderer0.clone();
      boolean boolean2 = statisticalBarRenderer1.equals(object0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setCompletePaint(categoryAxis0.DEFAULT_AXIS_LABEL_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24784()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      BarRenderer.setDefaultShadowsVisible(false);
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      statisticalBarRenderer1.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) statisticalBarRenderer1.ZERO, "Y.U~");
      statisticalLineAndShapeRenderer0.setSeriesLinesVisible(500, false);
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("defects4j.instrumentation.enabled");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      CategoryPlot categoryPlot1 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer2);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot1, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24693()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(694);
      statisticalBarRenderer0.setSeriesURLGenerator(694, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) statisticalBarRenderer0.ZERO, "ItemLabelGenerator not cloneable.");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("R/6Ft");
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24564()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(0.0, "R/6Ft");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis((String) null);
      categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_AXIS_LINE_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer2.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setCompletePaint(statisticalBarRenderer1.DEFAULT_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24540()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6);
      statisticalBarRenderer0.setSeriesURLGenerator(694, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) statisticalBarRenderer0.ZERO, "ItemLabelGenerator not cloneable.");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.valueToString((-1806.3111910271764));
      String string1 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("R/6Ft");
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24511()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, false);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(243, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      Point point0 = new Point(6, (-785));
      LogAxis logAxis0 = new LogAxis("Null 'plot' argument.");
      NumberTickUnit numberTickUnit1 = logAxis0.getTickUnit();
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0);
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24408()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(264);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(264, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      Point point0 = new Point(6, (-785));
      LogAxis logAxis0 = new LogAxis("Null 'plot' argument.");
      NumberTickUnit numberTickUnit1 = logAxis0.getTickUnit();
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0);
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24372()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(243, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      CategoryPlot categoryPlot1 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24324()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6);
      statisticalBarRenderer0.setSeriesURLGenerator(694, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) statisticalBarRenderer0.ZERO, "ItemLabelGenerator not cloneable.");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("R/6Ft");
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24197()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      statisticalLineAndShapeRenderer0.setBaseLegendTextFont(statisticalBarRenderer0.DEFAULT_VALUE_LABEL_FONT);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(243, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      CategoryPlot categoryPlot1 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      CategoryAxis categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24129()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) statisticalBarRenderer0.ZERO, "ItemLabelGenerator not cloneable.");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("R/6Ft");
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24081()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6);
      statisticalBarRenderer0.setSeriesURLGenerator(694, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) statisticalBarRenderer0.ZERO, "R/6Ft");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("R/6Ft");
      categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17725()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) statisticalLineAndShapeRenderer0.ZERO, "R/6Ft");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, (CategoryAxis) null, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      CategoryAxis categoryAxis0 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, (CategoryDataset) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21125()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) statisticalLineAndShapeRenderer0.ZERO, "WPn@@");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, (CategoryAxis) null, cyclicNumberAxis0, statisticalLineAndShapeRenderer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalLineAndShapeRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21949()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5669()  throws Throwable  {
    try {
      AreaRenderer areaRenderer0 = new AreaRenderer();
      CategoryTextAnnotation categoryTextAnnotation0 = new CategoryTextAnnotation("7C4`a", "7C4`a", (double) areaRenderer0.ZERO);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((double) areaRenderer0.ZERO, "fCDXJ +d-/,Qdo{w");
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      CategoryAxis categoryAxis0 = new CategoryAxis();
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultStatisticalCategoryDataset0, categoryAxis0, cyclicNumberAxis0, areaRenderer0);
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems();
      Shape shape0 = levelRenderer0.getLegendShape(10);
      LegendItemCollection legendItemCollection1 = areaRenderer0.getLegendItems_original();
      CategoryToolTipGenerator categoryToolTipGenerator0 = levelRenderer0.getSeriesToolTipGenerator(3);
      SubCategoryAxis subCategoryAxis0 = new SubCategoryAxis("mk4?!j5d|N5w!~H");
      CyclicNumberAxis cyclicNumberAxis1 = new CyclicNumberAxis(0.05, "DomainOrder.DESCENDING");
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset1 = new DefaultStatisticalCategoryDataset();
      CategoryPlot categoryPlot1 = new CategoryPlot(defaultStatisticalCategoryDataset1, categoryAxis0, cyclicNumberAxis0, areaRenderer0);
      LevelRenderer levelRenderer1 = new LevelRenderer();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot(categoryAxis0);
      StandardEntityCollection standardEntityCollection0 = new StandardEntityCollection();
      ChartRenderingInfo chartRenderingInfo0 = new ChartRenderingInfo(standardEntityCollection0);
      PlotRenderingInfo plotRenderingInfo0 = chartRenderingInfo0.getPlotInfo();
      ScrollPane scrollPane0 = null;
      scrollPane0 = new ScrollPane();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3954()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test3()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3954()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup1()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup2()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup3()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test57933()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup4()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2872()  throws Throwable  {
    try {
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("Null 'paint' argument.");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2856()  throws Throwable  {
    try {
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("w6<");
      levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      statisticalBarRenderer0.setErrorIndicatorStroke(lineRenderer3D0.DEFAULT_STROKE);
      lineRenderer3D0.setXOffset(0.2);
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2838()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      FileSystemHandling fileSystemHandling0 = new FileSystemHandling();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      MeterPlot meterPlot0 = new MeterPlot();
      Range range0 = meterPlot0.getRange();
      LogarithmicAxis logarithmicAxis1 = new LogarithmicAxis("N5]R:bXhkjMQ?_t");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis1);
      combinedRangeCategoryPlot0.zoom(0.2);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2825()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      boolean boolean0 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      LogarithmicAxis logarithmicAxis1 = new LogarithmicAxis("");
      logarithmicAxis1.centerRange(0.05);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis1);
      levelRenderer0.setPlot(combinedRangeCategoryPlot1);
      String[] stringArray0 = new String[9];
      stringArray0[0] = "";
      stringArray0[1] = "";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "";
      stringArray0[5] = "";
      stringArray0[6] = "";
      stringArray0[7] = "";
      CategoryPlot categoryPlot0 = new CategoryPlot();
      levelRenderer0.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2824()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      boolean boolean0 = FileSystemHandling.setPermissions((EvoSuiteFile) null, true, false, true);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      boolean boolean2 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      LogarithmicAxis logarithmicAxis1 = new LogarithmicAxis("");
      logarithmicAxis1.centerRange(0.05);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis1);
      levelRenderer0.setPlot(combinedRangeCategoryPlot1);
      logarithmicAxis1.setRangeWithMargins(0.0, 1.0E-100);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "";
      stringArray0[1] = "";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "";
      stringArray0[5] = "";
      stringArray0[6] = "";
      stringArray0[7] = "";
      CategoryPlot categoryPlot0 = new CategoryPlot();
      levelRenderer0.setPlot(combinedRangeCategoryPlot1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2810()  throws Throwable  {
    try {
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("w6<");
      levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2797()  throws Throwable  {
    try {
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(4877.470678, 0.0, "+ j7s");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(cyclicNumberAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2795()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      boolean boolean0 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      LogarithmicAxis logarithmicAxis1 = new LogarithmicAxis("");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis1);
      levelRenderer0.setPlot(combinedRangeCategoryPlot1);
      String[] stringArray0 = new String[9];
      stringArray0[0] = "";
      stringArray0[1] = "";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "";
      stringArray0[5] = "";
      stringArray0[6] = "";
      CategoryPlot categoryPlot0 = new CategoryPlot();
      levelRenderer0.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2728()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      FileSystemHandling fileSystemHandling0 = new FileSystemHandling();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      MeterPlot meterPlot0 = new MeterPlot();
      Range range0 = meterPlot0.getRange();
      logarithmicAxis0.setRange(range0, true, true);
      levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      CategoryPlot categoryPlot0 = new CategoryPlot();
      levelRenderer0.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2709()  throws Throwable  {
    try {
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("+ j7s");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      combinedRangeCategoryPlot0.zoom(2.302585092994046);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2693()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      levelRenderer0.setAutoPopulateSeriesStroke(false);
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setItemMargin(340.0);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(1.0E-8);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(cyclicNumberAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2650()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      boolean boolean0 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      LogarithmicAxis logarithmicAxis1 = new LogarithmicAxis((String) null);
      logarithmicAxis1.centerRange(0.05);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis1);
      levelRenderer0.setPlot(combinedRangeCategoryPlot1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2625()  throws Throwable  {
    try {
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("+ j7s");
      JDBCXYDataset jDBCXYDataset0 = new JDBCXYDataset((Connection) null);
      Range range0 = jDBCXYDataset0.getRangeBounds(true);
      logarithmicAxis0.setRange(range0, true, true);
      levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_VALUE_LABEL_PAINT);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      CategoryPlot categoryPlot0 = new CategoryPlot();
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2542()  throws Throwable  {
    try {
      FileSystemHandling fileSystemHandling0 = new FileSystemHandling();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("Null 'generator' argument.");
      LogAxis logAxis0 = new LogAxis();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logAxis0);
      combinedRangeCategoryPlot0.zoom((-1825.5));
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2528()  throws Throwable  {
    try {
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("+ j7s");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      combinedRangeCategoryPlot0.zoom((-115.95));
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2492()  throws Throwable  {
    try {
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("w6<");
      levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      statisticalBarRenderer0.setErrorIndicatorStroke(lineRenderer3D0.DEFAULT_STROKE);
      lineRenderer3D0.setXOffset(0.2);
      CategoryPlot categoryPlot0 = new CategoryPlot();
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2472()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      boolean boolean0 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      Stroke stroke0 = combinedRangeCategoryPlot0.getOutlineStroke();
      CategoryLineAnnotation categoryLineAnnotation0 = new CategoryLineAnnotation(0.2, 2.0F, true, 3.0, combinedRangeCategoryPlot0.DEFAULT_OUTLINE_PAINT, stroke0);
      boolean boolean2 = levelRenderer0.removeAnnotation(categoryLineAnnotation0);
      LogarithmicAxis logarithmicAxis1 = new LogarithmicAxis("");
      logarithmicAxis1.centerRange(0.05);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis1);
      levelRenderer0.setPlot(combinedRangeCategoryPlot1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2450()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      FileSystemHandling fileSystemHandling0 = new FileSystemHandling();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      MeterPlot meterPlot0 = new MeterPlot();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2452()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      DefaultValueDataset defaultValueDataset0 = new DefaultValueDataset((double) levelRenderer0.ZERO);
      MeterPlot meterPlot0 = new MeterPlot(defaultValueDataset0);
      Range range0 = meterPlot0.getRange();
      logarithmicAxis0.setRange(range0, true, true);
      levelRenderer0.setBaseLegendTextPaint(meterPlot0.DEFAULT_OUTLINE_PAINT);
      CategoryPlot categoryPlot0 = new CategoryPlot();
      levelRenderer0.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2371()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setItemMargin(340.0);
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      statisticalLineAndShapeRenderer0.setBaseShapesFilled(false);
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer1 = new StatisticalLineAndShapeRenderer();
      statisticalLineAndShapeRenderer1.setUseSeriesOffset(true);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      CategoryPlot categoryPlot0 = new CategoryPlot();
      levelRenderer0.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2280()  throws Throwable  {
    try {
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("w6<");
      levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT);
      LogarithmicAxis logarithmicAxis1 = new LogarithmicAxis("");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      combinedRangeCategoryPlot0.zoom(500);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2267()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT);
      LogarithmicAxis logarithmicAxis1 = new LogarithmicAxis("]|y/D+k8^");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis1);
      combinedRangeCategoryPlot0.zoom(2.0F);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2266()  throws Throwable  {
    try {
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(4877.470678, 0.0, "+ j7s");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(cyclicNumberAxis0);
      combinedRangeCategoryPlot0.zoom(0.05);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2253()  throws Throwable  {
    try {
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("+ j7s");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      combinedRangeCategoryPlot0.zoom(255.0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2071()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1946()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      boolean boolean0 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      LogarithmicAxis logarithmicAxis1 = new LogarithmicAxis("");
      logarithmicAxis1.centerRange(0.05);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot1 = new CombinedRangeCategoryPlot(logarithmicAxis1);
      levelRenderer0.setPlot(combinedRangeCategoryPlot1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1903()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      FileSystemHandling fileSystemHandling0 = new FileSystemHandling();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      MeterPlot meterPlot0 = new MeterPlot();
      Range range0 = meterPlot0.getRange();
      logarithmicAxis0.setRange(range0, true, true);
      levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      combinedRangeCategoryPlot0.zoom(1.0E-100);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1900()  throws Throwable  {
    try {
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("+ j7s");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      combinedRangeCategoryPlot0.zoom(0.0F);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test541()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      combinedRangeCategoryPlot0.zoom(1.0E-100);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2710()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      combinedRangeCategoryPlot0.zoom(2.302585092994046);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3419()  throws Throwable  {
    try {
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot((ValueAxis) null);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3505()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems_original();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      combinedRangeCategoryPlot0.zoom(1.0E-100);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup5()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup6()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LogarithmicAxis logarithmicAxis0 = new LogarithmicAxis("org.jfree.chart.title.Title");
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(logarithmicAxis0);
      levelRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      levelRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test119419()  throws Throwable  {
    try {
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot();
      boxAndWhiskerRenderer0.setPlot(combinedDomainCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      boxAndWhiskerRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11841()  throws Throwable  {
    try {
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      CategoryPlot categoryPlot0 = new CategoryPlot();
      boxAndWhiskerRenderer0.setPlot(categoryPlot0);
      BoxAndWhiskerRenderer boxAndWhiskerRenderer1 = new BoxAndWhiskerRenderer();
      LegendItemCollection legendItemCollection0 = boxAndWhiskerRenderer1.getLegendItems_original();
      LegendItemCollection legendItemCollection1 = boxAndWhiskerRenderer1.getLegendItems_original();
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      boxAndWhiskerRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27207()  throws Throwable  {
    try {
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      GroupedStackedBarRenderer groupedStackedBarRenderer0 = new GroupedStackedBarRenderer();
      LegendItemCollection legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original();
      LegendItemCollection legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems();
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot(categoryAxis3D0);
      StandardCategorySeriesLabelGenerator standardCategorySeriesLabelGenerator0 = new StandardCategorySeriesLabelGenerator();
      groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0);
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MockDate mockDate0 = new MockDate();
      TimeZone timeZone0 = TimeZone.getTimeZone("E");
      Locale locale0 = Locale.CANADA;
      Quarter quarter0 = new Quarter(mockDate0, timeZone0, locale0);
      MockDate mockDate1 = (MockDate)DateAxis.DEFAULT_ANCHOR_DATE;
      Year year0 = new Year(mockDate1, timeZone0);
      Week week0 = new Week(3, year0);
      PeriodAxis periodAxis0 = new PeriodAxis("E", quarter0, week0, timeZone0, locale0);
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0);
      groupedStackedBarRenderer0.setPlot(categoryPlot0);
      CategoryToolTipGenerator categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1);
      Vector<Locale.LanguageRange> vector0 = new Vector<Locale.LanguageRange>();
      ArrayDeque<Locale> arrayDeque0 = new ArrayDeque<Locale>();
      categoryPlot0.setRangeMinorGridlinePaint(boxAndWhiskerRenderer0.DEFAULT_VALUE_LABEL_PAINT);
      boolean boolean1 = arrayDeque0.add(locale0);
      Locale locale1 = Locale.lookup(vector0, arrayDeque0);
      LegendItemCollection legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems();
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      DateAxis dateAxis0 = new DateAxis("{0}", timeZone0);
      groupedStackedBarRenderer0.setPlot(categoryPlot0);
      CategoryToolTipGenerator categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(62);
      LegendItemCollection legendItemCollection3 = groupedStackedBarRenderer0.getLegendItems();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot1 = new CombinedDomainCategoryPlot();
      groupedStackedBarRenderer0.setPlot(combinedDomainCategoryPlot1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      groupedStackedBarRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26884()  throws Throwable  {
    try {
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      GroupedStackedBarRenderer groupedStackedBarRenderer0 = new GroupedStackedBarRenderer();
      LegendItemCollection legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original();
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot(categoryAxis3D0);
      StandardCategorySeriesLabelGenerator standardCategorySeriesLabelGenerator0 = new StandardCategorySeriesLabelGenerator();
      groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0);
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MockDate mockDate0 = new MockDate();
      TimeZone timeZone0 = TimeZone.getTimeZone("E");
      Locale locale0 = Locale.KOREA;
      Quarter quarter0 = new Quarter(mockDate0, timeZone0, locale0);
      MockDate mockDate1 = (MockDate)DateAxis.DEFAULT_ANCHOR_DATE;
      Year year0 = new Year(mockDate1, timeZone0);
      Week week0 = new Week(3, year0);
      PeriodAxis periodAxis0 = new PeriodAxis("E", quarter0, week0, timeZone0, locale0);
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0);
      groupedStackedBarRenderer0.setPlot(categoryPlot0);
      CategoryToolTipGenerator categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1);
      LegendItemCollection legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems();
      CategoryPlot categoryPlot1 = new CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, boxAndWhiskerRenderer0);
      JFreeChart jFreeChart0 = new JFreeChart("/@Bed=5C", categoryPlot0);
      CategoryPlot categoryPlot2 = jFreeChart0.getCategoryPlot();
      groupedStackedBarRenderer0.setPlot(categoryPlot2);
      CategoryToolTipGenerator categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator((-349));
      LegendItemCollection legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot1 = new CombinedDomainCategoryPlot();
      CategoryPlot categoryPlot3 = new CategoryPlot();
      DrawingSupplier drawingSupplier0 = categoryPlot1.getDrawingSupplier();
      categoryPlot3.setDrawingSupplier(drawingSupplier0);
      groupedStackedBarRenderer0.setPlot(categoryPlot3);
      DefaultCategoryItemRenderer defaultCategoryItemRenderer0 = new DefaultCategoryItemRenderer();
      Boolean boolean1 = defaultCategoryItemRenderer0.getSeriesShapesVisible((-349));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      groupedStackedBarRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24970_dup1()  throws Throwable  {
    try {
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      GroupedStackedBarRenderer groupedStackedBarRenderer0 = new GroupedStackedBarRenderer();
      LegendItemCollection legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original();
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot(categoryAxis3D0);
      StandardCategorySeriesLabelGenerator standardCategorySeriesLabelGenerator0 = new StandardCategorySeriesLabelGenerator();
      groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0);
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MockDate mockDate0 = new MockDate();
      TimeZone timeZone0 = TimeZone.getTimeZone("E");
      Locale locale0 = Locale.CANADA;
      Quarter quarter0 = new Quarter(mockDate0, timeZone0, locale0);
      MockDate mockDate1 = (MockDate)DateAxis.DEFAULT_ANCHOR_DATE;
      Year year0 = new Year(mockDate1, timeZone0);
      Week week0 = new Week(3, year0);
      PeriodAxis periodAxis0 = new PeriodAxis("E", quarter0, week0, timeZone0, locale0);
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0);
      groupedStackedBarRenderer0.setPlot(categoryPlot0);
      CategoryToolTipGenerator categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1);
      LegendItemCollection legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems();
      CategoryPlot categoryPlot1 = new CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, boxAndWhiskerRenderer0);
      JFreeChart jFreeChart0 = new JFreeChart("/@Bed=5C", categoryPlot0);
      CategoryPlot categoryPlot2 = jFreeChart0.getCategoryPlot();
      groupedStackedBarRenderer0.setPlot(categoryPlot2);
      CategoryToolTipGenerator categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator((-349));
      LegendItemCollection legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot1 = new CombinedDomainCategoryPlot();
      CategoryPlot categoryPlot3 = new CategoryPlot();
      DrawingSupplier drawingSupplier0 = categoryPlot1.getDrawingSupplier();
      categoryPlot3.setDrawingSupplier(drawingSupplier0);
      groupedStackedBarRenderer0.setPlot(categoryPlot3);
      DefaultCategoryItemRenderer defaultCategoryItemRenderer0 = new DefaultCategoryItemRenderer();
      Boolean boolean1 = defaultCategoryItemRenderer0.getSeriesShapesVisible((-349));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      groupedStackedBarRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25961()  throws Throwable  {
    try {
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      boolean boolean0 = BarRenderer.getDefaultShadowsVisible();
      GroupedStackedBarRenderer groupedStackedBarRenderer0 = new GroupedStackedBarRenderer();
      LegendItemCollection legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original();
      LegendItemCollection legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems();
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot(categoryAxis3D0);
      StandardCategorySeriesLabelGenerator standardCategorySeriesLabelGenerator0 = new StandardCategorySeriesLabelGenerator();
      groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0);
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MockDate mockDate0 = new MockDate();
      TimeZone timeZone0 = TimeZone.getTimeZone("E");
      Locale locale0 = Locale.CANADA;
      Quarter quarter0 = new Quarter(mockDate0, timeZone0, locale0);
      MockDate mockDate1 = (MockDate)DateAxis.DEFAULT_ANCHOR_DATE;
      Year year0 = new Year(mockDate1, timeZone0);
      Week week0 = new Week(3, year0);
      PeriodAxis periodAxis0 = new PeriodAxis("E", quarter0, week0, timeZone0, locale0);
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0);
      groupedStackedBarRenderer0.setPlot(categoryPlot0);
      CategoryToolTipGenerator categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1);
      Vector<Locale.LanguageRange> vector0 = new Vector<Locale.LanguageRange>();
      ArrayDeque<Locale> arrayDeque0 = new ArrayDeque<Locale>();
      boolean boolean1 = arrayDeque0.add(locale0);
      Locale locale1 = Locale.lookup(vector0, arrayDeque0);
      LegendItemCollection legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems();
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      DateAxis dateAxis0 = new DateAxis("{0}", timeZone0);
      groupedStackedBarRenderer0.setPlot(categoryPlot0);
      CategoryToolTipGenerator categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(62);
      LegendItemCollection legendItemCollection3 = groupedStackedBarRenderer0.getLegendItems();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot1 = new CombinedDomainCategoryPlot();
      groupedStackedBarRenderer0.setPlot(combinedDomainCategoryPlot1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      groupedStackedBarRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16168()  throws Throwable  {
    try {
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      GroupedStackedBarRenderer groupedStackedBarRenderer0 = new GroupedStackedBarRenderer();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      CategoryLineAnnotation categoryLineAnnotation0 = new CategoryLineAnnotation(boxAndWhiskerRenderer0.ZERO, 10, boxAndWhiskerRenderer0.ZERO, 0.0, boxAndWhiskerRenderer0.DEFAULT_VALUE_LABEL_PAINT, combinedRangeCategoryPlot0.DEFAULT_GRIDLINE_STROKE);
      boolean boolean0 = combinedRangeCategoryPlot0.removeAnnotation((CategoryAnnotation) categoryLineAnnotation0);
      groupedStackedBarRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      groupedStackedBarRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22958()  throws Throwable  {
    try {
      GroupedStackedBarRenderer groupedStackedBarRenderer0 = new GroupedStackedBarRenderer();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      groupedStackedBarRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      groupedStackedBarRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3284()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      FileSystemHandling fileSystemHandling0 = new FileSystemHandling();
      BasicStroke basicStroke0 = (BasicStroke)WaferMapPlot.DEFAULT_CROSSHAIR_STROKE;
      minMaxCategoryRenderer0.setGroupStroke(basicStroke0);
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot();
      minMaxCategoryRenderer0.setPlot(combinedDomainCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28453()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot();
      minMaxCategoryRenderer0.setPlot(combinedDomainCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15888()  throws Throwable  {
    try {
      boolean boolean0 = NetworkHandling.createRemoteTextFile((EvoSuiteURL) null, "org.jfree.chart.util.RectangleInsets");
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      SubCategoryAxis subCategoryAxis0 = new SubCategoryAxis("N!T[wr~UuG( };{>4fA");
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot(subCategoryAxis0);
      lineRenderer3D0.setPlot(combinedDomainCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      lineRenderer3D0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15814()  throws Throwable  {
    try {
      LayeredBarRenderer layeredBarRenderer0 = new LayeredBarRenderer();
      layeredBarRenderer0.setSeriesBarWidth(0, 292.5277);
      SubCategoryAxis subCategoryAxis0 = new SubCategoryAxis("");
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot(subCategoryAxis0);
      CategoryTextAnnotation categoryTextAnnotation0 = new CategoryTextAnnotation(" it is no IntervalXYDataset", 1.0F, 0.05);
      boolean boolean0 = combinedDomainCategoryPlot0.removeAnnotation((CategoryAnnotation) categoryTextAnnotation0, true);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      lineRenderer3D0.setPlot(combinedDomainCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      lineRenderer3D0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15239()  throws Throwable  {
    try {
      LayeredBarRenderer layeredBarRenderer0 = new LayeredBarRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      SubCategoryAxis subCategoryAxis0 = new SubCategoryAxis("N!T[wr~UuG( };{>4fA");
      CombinedDomainCategoryPlot combinedDomainCategoryPlot0 = new CombinedDomainCategoryPlot(subCategoryAxis0);
      lineRenderer3D0.setPlot(combinedDomainCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      lineRenderer3D0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44070()  throws Throwable  {
    try {
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      CategoryPlot categoryPlot0 = new CategoryPlot();
      lineRenderer3D0.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      lineRenderer3D0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35164()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      Range range0 = new Range(0.0, (double) scatterRenderer0.ZERO);
      ModuloAxis moduloAxis0 = new ModuloAxis("j", range0);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(moduloAxis0);
      scatterRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      scatterRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12806()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      CategoryLineAnnotation categoryLineAnnotation0 = new CategoryLineAnnotation(minMaxCategoryRenderer0.ZERO, (-1600.27), minMaxCategoryRenderer0.ZERO, 460.4, minMaxCategoryRenderer0.DEFAULT_VALUE_LABEL_PAINT, minMaxCategoryRenderer0.DEFAULT_OUTLINE_STROKE);
      Layer layer0 = Layer.BACKGROUND;
      minMaxCategoryRenderer0.addAnnotation((CategoryAnnotation) categoryLineAnnotation0, layer0);
      boolean boolean0 = FileSystemHandling.shouldAllThrowIOExceptions();
      LegendItemCollection legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems();
      MinMaxCategoryRenderer minMaxCategoryRenderer1 = new MinMaxCategoryRenderer();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      minMaxCategoryRenderer1.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer1.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12625()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      LegendItemCollection legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems();
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      statisticalLineAndShapeRenderer0.setUseOutlinePaint(false);
      LegendItemCollection legendItemCollection1 = new LegendItemCollection();
      SubCategoryAxis subCategoryAxis0 = new SubCategoryAxis("");
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      minMaxCategoryRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12556()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      CategoryLineAnnotation categoryLineAnnotation0 = new CategoryLineAnnotation(minMaxCategoryRenderer0.ZERO, (-1600.27), minMaxCategoryRenderer0.ZERO, 460.4, minMaxCategoryRenderer0.DEFAULT_VALUE_LABEL_PAINT, minMaxCategoryRenderer0.DEFAULT_OUTLINE_STROKE);
      Layer layer0 = Layer.BACKGROUND;
      boolean boolean0 = FileSystemHandling.shouldAllThrowIOExceptions();
      LegendItemCollection legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems();
      MinMaxCategoryRenderer minMaxCategoryRenderer1 = new MinMaxCategoryRenderer();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      minMaxCategoryRenderer1.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer1.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12327()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      byte[] byteArray0 = new byte[9];
      byteArray0[0] = (byte)19;
      byteArray0[1] = (byte)1;
      byteArray0[2] = (byte)32;
      byteArray0[3] = (byte) (-92);
      byteArray0[4] = (byte)100;
      byteArray0[5] = (byte) (-47);
      byteArray0[6] = (byte)23;
      byteArray0[7] = (byte)118;
      byteArray0[8] = (byte)79;
      boolean boolean0 = FileSystemHandling.appendDataToFile((EvoSuiteFile) null, byteArray0);
      LegendItemCollection legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems();
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      CategoryPlot categoryPlot0 = new CategoryPlot();
      minMaxCategoryRenderer0.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12166()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      CategoryLineAnnotation categoryLineAnnotation0 = new CategoryLineAnnotation(minMaxCategoryRenderer0.ZERO, (-1600.27), minMaxCategoryRenderer0.ZERO, 460.4, minMaxCategoryRenderer0.DEFAULT_VALUE_LABEL_PAINT, minMaxCategoryRenderer0.DEFAULT_OUTLINE_STROKE);
      Layer layer0 = Layer.BACKGROUND;
      minMaxCategoryRenderer0.addAnnotation((CategoryAnnotation) categoryLineAnnotation0, layer0);
      LegendItemCollection legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems();
      MinMaxCategoryRenderer minMaxCategoryRenderer1 = new MinMaxCategoryRenderer();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      minMaxCategoryRenderer1.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer1.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12454()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      LegendItemCollection legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems();
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      statisticalLineAndShapeRenderer0.setUseOutlinePaint(false);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems_original();
      SubCategoryAxis subCategoryAxis0 = new SubCategoryAxis("");
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultStatisticalCategoryDataset0, subCategoryAxis0, (ValueAxis) null, statisticalLineAndShapeRenderer0);
      minMaxCategoryRenderer0.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12788()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      LegendItemCollection legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems();
      MinMaxCategoryRenderer minMaxCategoryRenderer1 = new MinMaxCategoryRenderer();
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      CategoryPlot categoryPlot0 = new CategoryPlot();
      MinMaxCategoryRenderer minMaxCategoryRenderer2 = new MinMaxCategoryRenderer();
      minMaxCategoryRenderer2.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer2.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8251()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      MinMaxCategoryRenderer minMaxCategoryRenderer1 = new MinMaxCategoryRenderer();
      CategoryPlot categoryPlot0 = new CategoryPlot();
      minMaxCategoryRenderer1.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer1.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8558()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      CategoryPlot categoryPlot0 = new CategoryPlot();
      minMaxCategoryRenderer0.setPlot(categoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      minMaxCategoryRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2082()  throws Throwable  {
    try {
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      Object[][] objectArray0 = new Object[1][1];
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems();
      Object[] objectArray1 = new Object[8];
      DefaultCategoryItemRenderer defaultCategoryItemRenderer0 = new DefaultCategoryItemRenderer();
      Object object0 = defaultCategoryItemRenderer0.clone();
      CategorySeriesLabelGenerator categorySeriesLabelGenerator0 = statisticalBarRenderer0.getLegendItemLabelGenerator();
      defaultCategoryItemRenderer0.setLegendItemToolTipGenerator(categorySeriesLabelGenerator0);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis((-3462.345870784), "{0}");
      cyclicNumberAxis0.setLabelPaint(((AbstractRenderer) object0).DEFAULT_OUTLINE_PAINT);
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot(cyclicNumberAxis0);
      statisticalBarRenderer0.setPlot(combinedRangeCategoryPlot0);
      defaultCategoryItemRenderer0.setSeriesShapesFilled(1160, false);
      objectArray1[0] = object0;
      objectArray1[1] = (Object) statisticalBarRenderer0;
      objectArray1[3] = (Object) statisticalBarRenderer0;
      objectArray1[4] = (Object) statisticalBarRenderer0;
      objectArray1[5] = (Object) statisticalBarRenderer0;
      objectArray1[6] = (Object) statisticalBarRenderer0;
      defaultCategoryItemRenderer0.setAutoPopulateSeriesOutlineStroke(true);
      objectArray1[7] = (Object) statisticalBarRenderer0;
      objectArray0[0] = objectArray1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalBarRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14890()  throws Throwable  {
    try {
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      statisticalBarRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      statisticalBarRenderer0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13944()  throws Throwable  {
    try {
      StackedBarRenderer3D stackedBarRenderer3D0 = new StackedBarRenderer3D((-775.0), (-775.0));
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D();
      categoryAxis3D0.setTickLabelFont((Comparable) stackedBarRenderer3D0.ZERO, stackedBarRenderer3D0.DEFAULT_VALUE_LABEL_FONT);
      LogAxis logAxis0 = new LogAxis();
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis3D0, logAxis0, stackedBarRenderer3D0);
      Paint paint0 = categoryPlot0.getBackgroundPaint();
      stackedBarRenderer3D0.setLegendTextPaint(81, paint0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      stackedBarRenderer3D0.getLegendItems();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}