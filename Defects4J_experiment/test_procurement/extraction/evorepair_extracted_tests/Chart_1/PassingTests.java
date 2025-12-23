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

public class PassingTests {

public void test25299()  throws Throwable  {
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
      boolean boolean1 = new Boolean(true);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(243, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryDataset categoryDataset0 = null;
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_TICK_MARK_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      statisticalBarRenderer0.getLegendItems_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24889()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(428);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      boolean boolean2 = FileSystemHandling.setPermissions((EvoSuiteFile) null, false, true, true);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(428, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      String string1 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryDataset categoryDataset0 = null;
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_TICK_MARK_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      statisticalBarRenderer0.getLegendItems_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24375()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(250);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(250, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryDataset categoryDataset0 = null;
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_TICK_MARK_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      statisticalBarRenderer0.getLegendItems_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24221()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original();
      CategoryItemLabelGenerator categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), true);
      statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, (CategoryItemLabelGenerator) null, true);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategoryURLGenerator categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(428);
      statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, (CategoryURLGenerator) null);
      LegendItemCollection legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems();
      boolean boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled();
      statisticalBarRenderer1.setSeriesURLGenerator(1, (CategoryURLGenerator) null);
      boolean boolean1 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      boolean boolean2 = FileSystemHandling.setPermissions((EvoSuiteFile) null, false, true, true);
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(428, "Y.U~");
      NumberTickUnit numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT;
      String string0 = numberTickUnit0.toString();
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryDataset categoryDataset0 = null;
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_TICK_MARK_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      statisticalBarRenderer0.getLegendItems_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23022()  throws Throwable  {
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
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryDataset categoryDataset0 = null;
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_TICK_MARK_STROKE);
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      statisticalBarRenderer0.getLegendItems_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20192()  throws Throwable  {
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
      cyclicNumberAxis0.setTickUnit(numberTickUnit0);
      CategoryAxis categoryAxis0 = new CategoryAxis("Y.U~");
      CategoryPlot categoryPlot0 = new CategoryPlot((CategoryDataset) null, categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0);
      StatisticalBarRenderer statisticalBarRenderer2 = new StatisticalBarRenderer();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      statisticalBarRenderer0.getLegendItems_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5783()  throws Throwable  {
    try {
      GroupedStackedBarRenderer groupedStackedBarRenderer0 = new GroupedStackedBarRenderer();
      LegendItemCollection legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems();
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategorySeriesLabelGenerator categorySeriesLabelGenerator0 = statisticalBarRenderer0.getLegendItemLabelGenerator();
      groupedStackedBarRenderer0.setLegendItemLabelGenerator(categorySeriesLabelGenerator0);
      boolean boolean0 = groupedStackedBarRenderer0.equals(groupedStackedBarRenderer0);
      StackedBarRenderer3D stackedBarRenderer3D0 = new StackedBarRenderer3D();
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte)1;
      byteArray0[1] = (byte)50;
      byteArray0[2] = (byte) (-24);
      byteArray0[3] = (byte) (-81);
      IndexColorModel indexColorModel0 = null;
      indexColorModel0 = new IndexColorModel(0, (-226), byteArray0, byteArray0, byteArray0, (byte) (-24));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27233()  throws Throwable  {
    try {
      LevelRenderer levelRenderer0 = new LevelRenderer();
      LegendItemCollection legendItemCollection0 = levelRenderer0.getLegendItems();
      NumberAxis3D numberAxis3D0 = new NumberAxis3D("yAFt~2#}fn");
      numberAxis3D0.setLowerMargin((double) levelRenderer0.ZERO);
      TextBlock textBlock0 = new TextBlock();
      TextBox textBox0 = new TextBox(textBlock0);
      RectangleInsets rectangleInsets0 = textBox0.getInteriorGap();
      numberAxis3D0.setTickLabelInsets(rectangleInsets0);
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D("");
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultStatisticalCategoryDataset0, categoryAxis3D0, numberAxis3D0, levelRenderer0);
      LegendItemCollection legendItemCollection1 = levelRenderer0.getLegendItems_original();
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      FileSystemHandling fileSystemHandling0 = new FileSystemHandling();
      NumberAxis3D numberAxis3D1 = new NumberAxis3D("org.jfree.chart.axis.CategoryLabelPositions");
      numberAxis3D0.setLowerMargin(0.2);
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset1 = new DefaultStatisticalCategoryDataset();
      CategoryAxis3D categoryAxis3D1 = new CategoryAxis3D((String) null);
      CategoryDataset categoryDataset0 = null;
      CategoryPlot categoryPlot1 = new CategoryPlot((CategoryDataset) null, categoryAxis3D1, numberAxis3D0, levelRenderer0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      levelRenderer0.getLegendItems_original();
    }

public void test6()  throws Throwable  {
    try {
      boolean boolean0 = true;
      StackedBarRenderer stackedBarRenderer0 = new StackedBarRenderer(true);
      IntervalMarker intervalMarker0 = new IntervalMarker(3.0, (-73.4514), stackedBarRenderer0.DEFAULT_VALUE_LABEL_PAINT);
      GradientPaintTransformer gradientPaintTransformer0 = intervalMarker0.getGradientPaintTransformer();
      stackedBarRenderer0.setGradientPaintTransformer((GradientPaintTransformer) null);
      CategorySeriesLabelGenerator categorySeriesLabelGenerator0 = stackedBarRenderer0.getLegendItemToolTipGenerator();
      stackedBarRenderer0.setLegendItemToolTipGenerator((CategorySeriesLabelGenerator) null);
      stackedBarRenderer0.removeAnnotations();
      DefaultCategoryItemRenderer defaultCategoryItemRenderer0 = new DefaultCategoryItemRenderer();
      Boolean boolean1 = defaultCategoryItemRenderer0.getSeriesVisibleInLegend(629);
      defaultCategoryItemRenderer0.setSeriesLinesVisible(0, (Boolean) null);
      defaultCategoryItemRenderer0.setUseOutlinePaint(true);
      LegendItemCollection legendItemCollection0 = defaultCategoryItemRenderer0.getLegendItems();
      CategoryPlot categoryPlot0 = new CategoryPlot();
      Object[][] objectArray0 = new Object[0][8];
      Object[] objectArray1 = new Object[9];
      objectArray1[0] = (Object) null;
      objectArray1[1] = (Object) categoryPlot0;
      Object object0 = stackedBarRenderer0.clone();
      objectArray1[2] = object0;
      objectArray1[3] = (Object) stackedBarRenderer0;
      objectArray1[4] = (Object) stackedBarRenderer0;
      objectArray1[5] = (Object) null;
      objectArray1[6] = (Object) null;
      objectArray1[7] = (Object) intervalMarker0;
      objectArray1[8] = (Object) categoryPlot0;
      JTable jTable0 = null;
      jTable0 = new JTable(objectArray0, objectArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12487()  throws Throwable  {
    try {
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      ExtendedCategoryAxis extendedCategoryAxis0 = new ExtendedCategoryAxis("");
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(0.05, 3.0, "Not implemented.");
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultStatisticalCategoryDataset0, extendedCategoryAxis0, cyclicNumberAxis0, boxAndWhiskerRenderer0);
      LegendItemCollection legendItemCollection0 = boxAndWhiskerRenderer0.getLegendItems();
      int int0 = (-850);
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer(true, false);
      float[] floatArray0 = new float[7];
      floatArray0[0] = 2.0F;
      floatArray0[1] = 0.0F;
      floatArray0[2] = (float) (-850);
      floatArray0[3] = 2.0F;
      floatArray0[4] = 3462.0F;
      floatArray0[5] = (float) 10;
      floatArray0[6] = (float) 10;
      Kernel kernel0 = null;
      kernel0 = new Kernel((-850), (-850), floatArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21546()  throws Throwable  {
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
      String string0 = "E";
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
      LegendItemCollection legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems();
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      DateAxis dateAxis0 = new DateAxis("{0}", timeZone0);
      Date date0 = dateAxis0.getMinimumDate();
      boolean boolean1 = mockDate1.before(date0);
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      Boolean boolean2 = null;
      scatterRenderer0.setSeriesShapesFilled(3, (Boolean) null);
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer(false, true);
      Stroke stroke0 = statisticalLineAndShapeRenderer0.getErrorIndicatorStroke();
      int int0 = (-67);
      byte[] byteArray0 = new byte[5];
      byteArray0[0] = (byte)0;
      byteArray0[1] = (byte)1;
      byteArray0[2] = (byte) (-95);
      byte byte0 = (byte) (-104);
      byteArray0[3] = (byte) (-104);
      byteArray0[4] = (byte)9;
      IndexColorModel indexColorModel0 = null;
      indexColorModel0 = new IndexColorModel((-67), 4, byteArray0, byteArray0, byteArray0, byteArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20236()  throws Throwable  {
    try {
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      boolean boolean0 = FileSystemHandling.createFolder((EvoSuiteFile) null);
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
      LegendItemCollection legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems();
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      PolarChartPanel polarChartPanel0 = null;
      polarChartPanel0 = new PolarChartPanel(jFreeChart0, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6320()  throws Throwable  {
    try {
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer();
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      LegendItemCollection legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems();
      minMaxCategoryRenderer0.setAutoPopulateSeriesPaint(true);
      boolean boolean0 = FileSystemHandling.shouldThrowIOException((EvoSuiteFile) null);
      CategoryPlot categoryPlot0 = new CategoryPlot();
      minMaxCategoryRenderer0.setPlot(categoryPlot0);
      minMaxCategoryRenderer0.setGroupStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      minMaxCategoryRenderer0.getLegendItems_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4257()  throws Throwable  {
    try {
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      LegendItemCollection legendItemCollection0 = scatterRenderer0.getLegendItems_original();
      int int0 = 0;
      scatterRenderer0.setDefaultEntityRadius(0);
      scatterRenderer0.setBaseShapesFilled(true);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LegendItem legendItem0 = lineRenderer3D0.getLegendItem(5, (-452));
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      CategoryTextAnnotation categoryTextAnnotation0 = new CategoryTextAnnotation("|2x!Mc^eyr09jX]", statisticalBarRenderer0.ZERO, 0.0);
      boolean boolean0 = statisticalBarRenderer0.removeAnnotation(categoryTextAnnotation0);
      double[] doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(0.0, 8.0, 8.0);
      LegendItemCollection legendItemCollection1 = lineRenderer3D0.getLegendItems();
      JPasswordField jPasswordField0 = null;
      jPasswordField0 = new JPasswordField("<E|it8pt 1FP", (-452));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4160()  throws Throwable  {
    try {
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      LegendItemCollection legendItemCollection0 = scatterRenderer0.getLegendItems_original();
      int int0 = 0;
      scatterRenderer0.setDefaultEntityRadius(0);
      scatterRenderer0.setBaseShapesFilled(true);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LegendItem legendItem0 = lineRenderer3D0.getLegendItem(5, (-452));
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      double[] doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, (double) lineRenderer3D0.ZERO, 0.0);
      LegendItemCollection legendItemCollection1 = lineRenderer3D0.getLegendItems();
      String string0 = "<E|it8pt 1FP";
      JPasswordField jPasswordField0 = new JPasswordField("<E|it8pt 1FP", 5);
      Color color0 = jPasswordField0.getDisabledTextColor();
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Integer integer1 = JLayeredPane.MODAL_LAYER;
      WaferMapRenderer waferMapRenderer0 = new WaferMapRenderer(integer0, integer1);
      Paint paint0 = waferMapRenderer0.getSeriesFillPaint(58);
      WaterfallBarRenderer waterfallBarRenderer0 = null;
      waterfallBarRenderer0 = new WaterfallBarRenderer(lineRenderer3D0.DEFAULT_VALUE_LABEL_PAINT, lineRenderer3D0.DEFAULT_OUTLINE_PAINT, (Paint) null, waferMapRenderer0.DEFAULT_PAINT);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4157()  throws Throwable  {
    try {
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      LegendItemCollection legendItemCollection0 = scatterRenderer0.getLegendItems_original();
      scatterRenderer0.setDefaultEntityRadius(0);
      scatterRenderer0.setBaseShapesFilled(true);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LegendItem legendItem0 = lineRenderer3D0.getLegendItem(5, (-452));
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      double[] doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, (double) lineRenderer3D0.ZERO, 0.0);
      LegendItemCollection legendItemCollection1 = lineRenderer3D0.getLegendItems();
      JPasswordField jPasswordField0 = new JPasswordField("<E|it8pt 1FP", 5);
      Color color0 = jPasswordField0.getDisabledTextColor();
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Integer integer1 = JLayeredPane.MODAL_LAYER;
      WaferMapRenderer waferMapRenderer0 = new WaferMapRenderer();
      Paint paint0 = waferMapRenderer0.getSeriesFillPaint(58);
      WaterfallBarRenderer waterfallBarRenderer0 = null;
      waterfallBarRenderer0 = new WaterfallBarRenderer(lineRenderer3D0.DEFAULT_VALUE_LABEL_PAINT, lineRenderer3D0.DEFAULT_OUTLINE_PAINT, (Paint) null, waferMapRenderer0.DEFAULT_PAINT);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4104()  throws Throwable  {
    try {
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      LegendItemCollection legendItemCollection0 = scatterRenderer0.getLegendItems_original();
      scatterRenderer0.setDefaultEntityRadius(0);
      scatterRenderer0.setBaseShapesFilled(true);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LegendItem legendItem0 = lineRenderer3D0.getLegendItem(5, (-452));
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      statisticalBarRenderer0.clearSeriesPaints(false);
      CategoryTextAnnotation categoryTextAnnotation0 = new CategoryTextAnnotation("Base item URL generator not cloneable.", "Base item URL generator not cloneable.", 1282.77);
      boolean boolean0 = statisticalBarRenderer0.removeAnnotation(categoryTextAnnotation0);
      double[] doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, (double) lineRenderer3D0.ZERO, 0.0);
      LegendItemCollection legendItemCollection1 = lineRenderer3D0.getLegendItems();
      JPasswordField jPasswordField0 = new JPasswordField("<E|it8pt 1FP", 5);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Integer integer1 = JLayeredPane.MODAL_LAYER;
      WaferMapRenderer waferMapRenderer0 = new WaferMapRenderer(integer0, integer1);
      waferMapRenderer0.setSeriesOutlineStroke(58, lineRenderer3D0.DEFAULT_STROKE);
      Paint paint0 = waferMapRenderer0.getSeriesFillPaint(58);
      WaterfallBarRenderer waterfallBarRenderer0 = null;
      waterfallBarRenderer0 = new WaterfallBarRenderer(lineRenderer3D0.DEFAULT_VALUE_LABEL_PAINT, lineRenderer3D0.DEFAULT_OUTLINE_PAINT, (Paint) null, waferMapRenderer0.DEFAULT_PAINT);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4042()  throws Throwable  {
    try {
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      LegendItemCollection legendItemCollection0 = scatterRenderer0.getLegendItems_original();
      scatterRenderer0.setDefaultEntityRadius(0);
      scatterRenderer0.setBaseShapesFilled(false);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LegendItem legendItem0 = lineRenderer3D0.getLegendItem(1, 5);
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      double[] doubleArray0 = statisticalBarRenderer0.calculateBarL0L1((double) scatterRenderer0.ZERO, (-1990.5090778), (-1970.7161078));
      LegendItemCollection legendItemCollection1 = lineRenderer3D0.getLegendItems();
      JPasswordField jPasswordField0 = new JPasswordField("Null 'painter' argument.", 68);
      StatisticalBarRenderer statisticalBarRenderer1 = new StatisticalBarRenderer();
      CategorySeriesLabelGenerator categorySeriesLabelGenerator0 = statisticalBarRenderer1.getLegendItemURLGenerator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'generator' argument.
      scatterRenderer0.setLegendItemLabelGenerator((CategorySeriesLabelGenerator) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3974()  throws Throwable  {
    try {
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      LegendItemCollection legendItemCollection0 = scatterRenderer0.getLegendItems_original();
      scatterRenderer0.setDefaultEntityRadius(0);
      scatterRenderer0.setBaseShapesFilled(true);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LegendItem legendItem0 = lineRenderer3D0.getLegendItem(5, (-452));
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      double[] doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, (double) lineRenderer3D0.ZERO, 0.0);
      LegendItemCollection legendItemCollection1 = lineRenderer3D0.getLegendItems();
      double[] doubleArray1 = statisticalBarRenderer0.calculateBarL0L1(0.0, (double) lineRenderer3D0.ZERO, 1446.9359);
      LegendItemCollection legendItemCollection2 = lineRenderer3D0.getLegendItems();
      JPasswordField jPasswordField0 = null;
      jPasswordField0 = new JPasswordField("')8Z?7Z^Tw%:", (-2481));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3845()  throws Throwable  {
    try {
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      LegendItemCollection legendItemCollection0 = scatterRenderer0.getLegendItems_original();
      scatterRenderer0.setDefaultEntityRadius(0);
      scatterRenderer0.setBaseShapesFilled(false);
      LayeredBarRenderer layeredBarRenderer0 = new LayeredBarRenderer();
      layeredBarRenderer0.setSeriesBarWidth(0, 292.5277);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LegendItem legendItem0 = lineRenderer3D0.getLegendItem(1, 5);
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      double[] doubleArray0 = statisticalBarRenderer0.calculateBarL0L1((double) scatterRenderer0.ZERO, (-1990.5090778), (-1970.7161078));
      LegendItemCollection legendItemCollection1 = lineRenderer3D0.getLegendItems();
      JPasswordField jPasswordField0 = new JPasswordField("Null 'painter' argument.", 58);
      Color color0 = jPasswordField0.getDisabledTextColor();
      WaterfallBarRenderer waterfallBarRenderer0 = new WaterfallBarRenderer(lineRenderer3D0.DEFAULT_WALL_PAINT, scatterRenderer0.DEFAULT_VALUE_LABEL_PAINT, lineRenderer3D0.DEFAULT_OUTLINE_PAINT, layeredBarRenderer0.DEFAULT_PAINT);
      ScatterRenderer scatterRenderer1 = new ScatterRenderer();
      CategorySeriesLabelGenerator categorySeriesLabelGenerator0 = waterfallBarRenderer0.getLegendItemURLGenerator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'generator' argument.
      scatterRenderer1.setLegendItemLabelGenerator((CategorySeriesLabelGenerator) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3575()  throws Throwable  {
    try {
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      LegendItemCollection legendItemCollection0 = scatterRenderer0.getLegendItems_original();
      scatterRenderer0.setDefaultEntityRadius(0);
      scatterRenderer0.setBaseShapesFilled(true);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LegendItem legendItem0 = lineRenderer3D0.getLegendItem(5, (-452));
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      statisticalBarRenderer0.clearSeriesPaints(false);
      CategoryTextAnnotation categoryTextAnnotation0 = new CategoryTextAnnotation("Base item URL generator not cloneable.", "Base item URL generator not cloneable.", 1282.77);
      boolean boolean0 = statisticalBarRenderer0.removeAnnotation(categoryTextAnnotation0);
      double[] doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, (double) lineRenderer3D0.ZERO, 0.0);
      LegendItemCollection legendItemCollection1 = lineRenderer3D0.getLegendItems();
      JPasswordField jPasswordField0 = new JPasswordField("<E|it8pt 1FP", 5);
      Color color0 = jPasswordField0.getDisabledTextColor();
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Integer integer1 = JLayeredPane.MODAL_LAYER;
      WaferMapRenderer waferMapRenderer0 = new WaferMapRenderer(integer0, integer1);
      waferMapRenderer0.setSeriesOutlineStroke(58, lineRenderer3D0.DEFAULT_STROKE);
      Paint paint0 = waferMapRenderer0.getSeriesFillPaint(58);
      WaterfallBarRenderer waterfallBarRenderer0 = null;
      waterfallBarRenderer0 = new WaterfallBarRenderer(lineRenderer3D0.DEFAULT_VALUE_LABEL_PAINT, lineRenderer3D0.DEFAULT_OUTLINE_PAINT, (Paint) null, waferMapRenderer0.DEFAULT_PAINT);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3373()  throws Throwable  {
    try {
      ScatterRenderer scatterRenderer0 = new ScatterRenderer();
      LegendItemCollection legendItemCollection0 = scatterRenderer0.getLegendItems_original();
      scatterRenderer0.setDefaultEntityRadius(0);
      scatterRenderer0.setBaseShapesFilled(true);
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      LegendItem legendItem0 = lineRenderer3D0.getLegendItem(5, (-452));
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      double[] doubleArray0 = statisticalBarRenderer0.calculateBarL0L1(1989.5154, (double) lineRenderer3D0.ZERO, 0.0);
      LegendItemCollection legendItemCollection1 = lineRenderer3D0.getLegendItems();
      JPasswordField jPasswordField0 = new JPasswordField("<E|it8pt 1FP", 5);
      Color color0 = jPasswordField0.getDisabledTextColor();
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Integer integer1 = JLayeredPane.MODAL_LAYER;
      WaferMapRenderer waferMapRenderer0 = new WaferMapRenderer(integer0, integer1);
      Paint paint0 = waferMapRenderer0.getSeriesFillPaint(58);
      WaterfallBarRenderer waterfallBarRenderer0 = null;
      waterfallBarRenderer0 = new WaterfallBarRenderer(lineRenderer3D0.DEFAULT_VALUE_LABEL_PAINT, lineRenderer3D0.DEFAULT_OUTLINE_PAINT, (Paint) null, waferMapRenderer0.DEFAULT_PAINT);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6430()  throws Throwable  {
    try {
      BarRenderer barRenderer0 = new BarRenderer();
      WaterfallBarRenderer waterfallBarRenderer0 = new WaterfallBarRenderer(barRenderer0.DEFAULT_OUTLINE_PAINT, barRenderer0.DEFAULT_OUTLINE_PAINT, barRenderer0.DEFAULT_VALUE_LABEL_PAINT, barRenderer0.DEFAULT_OUTLINE_PAINT);
      Object object0 = waterfallBarRenderer0.clone();
      JProgressBar jProgressBar0 = new JProgressBar((-6), (-6));
      BoxAndWhiskerRenderer boxAndWhiskerRenderer0 = new BoxAndWhiskerRenderer();
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      lineRenderer3D0.setSeriesShapesFilled(87, (Boolean) null);
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D();
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, (ValueAxis) null, barRenderer0);
      JFreeChart jFreeChart0 = new JFreeChart("`LxLJe", categoryPlot0);
      BufferedImage bufferedImage0 = jFreeChart0.createBufferedImage(87, 87);
      BufferedImageRenderingSource bufferedImageRenderingSource0 = new BufferedImageRenderingSource(bufferedImage0);
      Graphics2D graphics2D0 = bufferedImageRenderingSource0.createGraphics2D();
      PlotOrientation plotOrientation0 = PlotOrientation.HORIZONTAL;
      CompoundBorder compoundBorder0 = new CompoundBorder();
      Rectangle rectangle0 = AbstractBorder.getInteriorRectangle((Component) jProgressBar0, (Border) compoundBorder0, 15, 10, 4, (-3511));
      LengthAdjustmentType lengthAdjustmentType0 = LengthAdjustmentType.NO_CHANGE;
      RectangleAnchor rectangleAnchor0 = RectangleAnchor.CENTER;
      Point2D point2D0 = waterfallBarRenderer0.calculateRangeMarkerTextAnchorPoint(graphics2D0, plotOrientation0, rectangle0, rectangle0, categoryPlot0.DEFAULT_INSETS, lengthAdjustmentType0, rectangleAnchor0);
      StatisticalBarRenderer statisticalBarRenderer0 = new StatisticalBarRenderer();
      LegendItemCollection legendItemCollection0 = statisticalBarRenderer0.getLegendItems();
      StandardEntityCollection standardEntityCollection0 = new StandardEntityCollection();
      lineRenderer3D0.clearSeriesStrokes(true);
      JDBCCategoryDataset jDBCCategoryDataset0 = null;
      jDBCCategoryDataset0 = new JDBCCategoryDataset((Connection) null, "Null 'paint' argument.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12521()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer(false, false);
      statisticalLineAndShapeRenderer0.setUseOutlinePaint(false);
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems_original();
      SubCategoryAxis subCategoryAxis0 = new SubCategoryAxis("");
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultStatisticalCategoryDataset0, subCategoryAxis0, (ValueAxis) null, minMaxCategoryRenderer0);
      minMaxCategoryRenderer0.setPlot(categoryPlot0);
      LegendItemCollection legendItemCollection1 = minMaxCategoryRenderer0.getLegendItems();
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer1 = new StatisticalLineAndShapeRenderer(false, true);
      statisticalLineAndShapeRenderer1.setUseOutlinePaint(true);
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer2 = new StatisticalLineAndShapeRenderer();
      LegendItemCollection legendItemCollection2 = statisticalLineAndShapeRenderer2.getLegendItems_original();
      LineRenderer3D lineRenderer3D0 = new LineRenderer3D();
      MinMaxCategoryRenderer minMaxCategoryRenderer1 = new MinMaxCategoryRenderer();
      minMaxCategoryRenderer0.setAutoPopulateSeriesOutlinePaint(true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Requires index >= 0.
      minMaxCategoryRenderer0.lookupLegendShape((-3343));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12328()  throws Throwable  {
    try {
      MinMaxCategoryRenderer minMaxCategoryRenderer0 = new MinMaxCategoryRenderer();
      StatisticalLineAndShapeRenderer statisticalLineAndShapeRenderer0 = new StatisticalLineAndShapeRenderer(false, false);
      statisticalLineAndShapeRenderer0.setUseOutlinePaint(false);
      LegendItemCollection legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems_original();
      SubCategoryAxis subCategoryAxis0 = new SubCategoryAxis("");
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      ValueAxis valueAxis0 = null;
      CategoryPlot categoryPlot0 = new CategoryPlot(defaultStatisticalCategoryDataset0, subCategoryAxis0, (ValueAxis) null, minMaxCategoryRenderer0);
      minMaxCategoryRenderer0.setPlot(categoryPlot0);
      LegendItemCollection legendItemCollection1 = minMaxCategoryRenderer0.getLegendItems();
      BarRenderer3D barRenderer3D0 = new BarRenderer3D(4.0, 0.0);
      AffineTransform affineTransform0 = new AffineTransform();
      AffineTransformOp affineTransformOp0 = new AffineTransformOp(affineTransform0, (RenderingHints) null);
      byte[] byteArray0 = new byte[1];
      byteArray0[0] = (byte)0;
      byte[] byteArray1 = new byte[2];
      byteArray1[0] = (byte)0;
      byteArray1[1] = (byte)0;
      IndexColorModel indexColorModel0 = null;
      indexColorModel0 = new IndexColorModel(10, 10, byteArray0, byteArray0, byteArray0, byteArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7398()  throws Throwable  {
    try {
      boolean boolean0 = FileSystemHandling.setPermissions((EvoSuiteFile) null, true, true, false);
      StackedBarRenderer3D stackedBarRenderer3D0 = new StackedBarRenderer3D();
      LegendItemCollection legendItemCollection0 = stackedBarRenderer3D0.getLegendItems();
      CombinedRangeCategoryPlot combinedRangeCategoryPlot0 = new CombinedRangeCategoryPlot();
      GanttRenderer ganttRenderer0 = new GanttRenderer();
      ganttRenderer0.setPlot(combinedRangeCategoryPlot0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      ganttRenderer0.getLegendItems_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}