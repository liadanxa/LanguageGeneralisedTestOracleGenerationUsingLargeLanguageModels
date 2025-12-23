// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.util.Iterator;
import org.apache.commons.math.analysis.UnivariateRealFunction;
import org.apache.commons.math.analysis.function.Abs;
import org.apache.commons.math.analysis.function.Acos;
import org.apache.commons.math.analysis.function.Acosh;
import org.apache.commons.math.analysis.function.Asinh;
import org.apache.commons.math.analysis.function.Atanh;
import org.apache.commons.math.analysis.function.Cosh;
import org.apache.commons.math.analysis.function.Exp;
import org.apache.commons.math.analysis.function.Floor;
import org.apache.commons.math.analysis.function.Gaussian;
import org.apache.commons.math.analysis.function.HarmonicOscillator;
import org.apache.commons.math.analysis.function.Inverse;
import org.apache.commons.math.analysis.function.Log1p;
import org.apache.commons.math.analysis.function.Log;
import org.apache.commons.math.analysis.function.Logistic;
import org.apache.commons.math.analysis.function.Logit;
import org.apache.commons.math.analysis.function.Power;
import org.apache.commons.math.analysis.function.Rint;
import org.apache.commons.math.analysis.function.Sigmoid;
import org.apache.commons.math.analysis.function.Sinc;
import org.apache.commons.math.analysis.function.Sqrt;
import org.apache.commons.math.analysis.function.Tanh;
import org.apache.commons.math.analysis.function.Ulp;
import org.apache.commons.math.linear.ArrayRealVector;
import org.apache.commons.math.linear.OpenMapRealMatrix;
import org.apache.commons.math.linear.OpenMapRealVector;
import org.apache.commons.math.linear.RealMatrix;
import org.apache.commons.math.linear.RealVector;
import org.apache.commons.math.util.OpenIntToDoubleHashMap;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test10608()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2442);
      openMapRealVector0.set((-2768.05));
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
      int int0 = (-1625);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector((-1625));
      int int1 = openMapRealVector2.getDimension();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector0, (-1625));
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 817 != 2,442
      openMapRealVector3.ebeMultiply((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10314()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2442);
      openMapRealVector0.set((-2768.05));
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
      int int0 = openMapRealVector0.getDimension();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0, (-133));
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2,309 != 2,442
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10301()  throws Throwable  {
    try {
      int int0 = 2442;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2442);
      double double0 = (-2768.05);
      openMapRealVector0.set((-2768.05));
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
      int int1 = openMapRealVector0.getDimension();
      int int2 = (-133);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0, (-133));
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2,309 != 2,442
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3321()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2433);
      openMapRealVector0.set((-2768.05));
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(openMapRealVector1);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 0 != 2,433
      openMapRealVector2.ebeMultiply((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3103()  throws Throwable  {
    try {
      int int0 = 2442;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2442);
      double double0 = (-2768.05);
      openMapRealVector0.set((-2768.05));
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
      int int1 = openMapRealVector0.getDimension();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0, (-133));
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2,309 != 2,442
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9133()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[1] = 0.036;
      doubleArray0[2] = (-1428.54);
      doubleArray0[3] = (-1.0);
      Double[] doubleArray1 = new Double[3];
      doubleArray1[0] = (Double) 0.036;
      doubleArray1[1] = (Double) (-1428.54);
      doubleArray1[2] = (Double) (-1428.54);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1, (-1.0));
      RealMatrix realMatrix0 = openMapRealVector0.outerProduct(doubleArray0);
      boolean boolean0 = openMapRealVector0.isDefaultValue(1.0E-12);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray1, 0.036);
      int int0 = openMapRealVector0.getDimension();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector2, 3);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12344()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[1] = 0.036;
      doubleArray0[2] = (-1428.54);
      doubleArray0[3] = 0.036;
      Double[] doubleArray1 = new Double[3];
      doubleArray1[0] = (Double) 0.036;
      doubleArray1[1] = (Double) (-1428.54);
      doubleArray1[2] = (Double) (-1428.54);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1, 0.036);
      RealMatrix realMatrix0 = openMapRealVector0.outerProduct(doubleArray0);
      boolean boolean0 = openMapRealVector0.isDefaultValue(1.0E-12);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray1, 0.036);
      int int0 = openMapRealVector0.getDimension();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector2, 3);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8423()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2433);
      openMapRealVector0.set((-2768.05));
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(2433);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12995()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[1] = 0.036;
      doubleArray0[2] = (-1428.54);
      doubleArray0[3] = 0.036;
      Double[] doubleArray1 = new Double[3];
      doubleArray1[0] = (Double) 0.036;
      doubleArray1[1] = (Double) (-1428.54);
      doubleArray1[2] = (Double) (-1428.54);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1, 0.036);
      RealMatrix realMatrix0 = openMapRealVector0.outerProduct(doubleArray0);
      boolean boolean0 = openMapRealVector0.isDefaultValue(1.0E-12);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray1, 0.036);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2399()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (-1878.989013616);
      doubleArray0[1] = 0.036;
      doubleArray0[2] = (-1428.53599003);
      doubleArray0[3] = (-1.0);
      doubleArray0[4] = 292.8674978026;
      doubleArray0[5] = 428.491955737;
      doubleArray0[6] = (-1146.0);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 428.491955737);
      Asinh asinh0 = new Asinh();
      RealVector realVector0 = openMapRealVector0.map(asinh0);
      openMapRealVector0.setEntry(1, 670.982485936);
      int int0 = openMapRealVector0.getMinIndex();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(1, 0.036);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector0.ebeMultiply(realVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1626()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2442);
      openMapRealVector0.set((-2768.05));
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0, 2442);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 4,884 != 2,442
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7763()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(900);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(900);
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = (-1.0);
      doubleArray0[2] = 1.0E-12;
      doubleArray0[3] = (double) 900;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      RealVector realVector0 = openMapRealVector2.mapSubtract(900.0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(85, 900);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.mapAdd((-159.1));
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(openMapRealVector0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 85 != 7
      openMapRealVector4.ebeMultiply(realVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8607()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[7];
      Double double0 = new Double(0);
      doubleArray0[0] = double0;
      Double double1 = new Double((double) doubleArray0[0]);
      doubleArray0[1] = double1;
      Double double2 = new Double((double) doubleArray0[0]);
      doubleArray0[2] = double2;
      Double double3 = new Double((double) doubleArray0[1]);
      doubleArray0[3] = double3;
      Double double4 = new Double(1.0);
      doubleArray0[4] = double4;
      Double double5 = new Double(1.0);
      doubleArray0[5] = double5;
      Double double6 = new Double((double) doubleArray0[5]);
      doubleArray0[6] = double6;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.mapAddToSelf((double) doubleArray0[0]);
      Iterator<RealVector.Entry> iterator0 = openMapRealVector0.sparseIterator();
      RealVector realVector0 = openMapRealVector1.add((RealVector) openMapRealVector2);
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) doubleArray0[5];
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.append(doubleArray1);
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.append((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector((RealVector) openMapRealVector0);
      openMapRealVector5.set((double) doubleArray0[4]);
      double double7 = openMapRealVector2.getNorm();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector5.ebeMultiply(realVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8517()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(124);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapSubtract((-1420.3111));
      Ulp ulp0 = new Ulp();
      double double0 = ulp0.value(2728.0);
      double[] doubleArray0 = openMapRealVector1.toArray();
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector1.map(ulp0);
      openMapRealVector0.set((-0.25220642884976113));
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      double double1 = openMapRealVector3.cosine(doubleArray0);
      double double2 = ulp0.value(4.547473508864641E-13);
      boolean boolean0 = openMapRealVector0.isDefaultValue(847.8273);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.ebeDivide(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8630()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(144);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(144, 144);
      RealVector realVector0 = openMapRealVector0.mapMultiply(144);
      double double0 = realVector0.dotProduct((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply(realVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.ebeMultiply_original(openMapRealVector0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.mapAdd(1.0E-12);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector4.ebeMultiply((RealVector) openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8763()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(127);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(127);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1768()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[6];
      Double double0 = new Double(1766.354374721);
      doubleArray0[0] = double0;
      Double double1 = new Double((double) doubleArray0[0]);
      doubleArray0[1] = double1;
      Double double2 = new Double(1.0E-12);
      doubleArray0[2] = double2;
      Double double3 = new Double(0.0);
      doubleArray0[3] = double3;
      Double double4 = new Double((double) doubleArray0[1]);
      doubleArray0[4] = double4;
      Double double5 = new Double(1.0E-12);
      doubleArray0[5] = double5;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test66()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(0, 1698);
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (double) 0;
      doubleArray0[1] = (double) 1698;
      doubleArray0[2] = (double) 0;
      doubleArray0[3] = 1.0E-12;
      doubleArray0[4] = (double) 0;
      doubleArray0[5] = (-108.5425251934706);
      doubleArray0[6] = (double) 0;
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0, (-1051.61));
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 0 != 7
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9942()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(129, 129, 129);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(129);
      Double[] doubleArray0 = new Double[1];
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.append((-1549.1285786));
      doubleArray0[0] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0, (double) doubleArray0[0]);
      boolean boolean0 = openMapRealVector0.equals(openMapRealVector3);
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.subtract(openMapRealVector0);
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector4.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9631()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(129, 129, 129);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(129);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.subtract(openMapRealVector0);
      Object object0 = new Object();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector((-562), (-562), 1.0E-12);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9788()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(608, 587, 608);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapMultiply(587);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(608);
      double[] doubleArray0 = new double[18];
      doubleArray0[0] = 1.0E-12;
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector1.mapSubtractToSelf(1.0E-12);
      doubleArray0[1] = 0.4342944622039795;
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector6 = openMapRealVector1.append((RealVector) openMapRealVector4);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 18 != 608
      openMapRealVector4.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10022()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((double) 0);
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = 1.0E-12;
      doubleArray0[2] = 1.0E-12;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append((RealVector) openMapRealVector0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector1.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9451()  throws Throwable  {
    try {
      Object object0 = new Object();
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(608, 2030);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0, 608);
      Log log0 = new Log();
      Double double0 = new Double(1254.2878026707506);
      Double double1 = new Double(0.0);
      double double2 = openMapRealVector1.getNorm();
      Double double3 = new Double(224.9);
      Double double4 = new Double(608);
      Double[] doubleArray0 = new Double[1];
      doubleArray0[0] = double3;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      Iterator<RealVector.Entry> iterator0 = openMapRealVector0.iterator();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector0, 2030);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.mapAdd(0.0);
      int int0 = openMapRealVector2.hashCode();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(608);
      openMapRealVector3.setSubVector(1, (RealVector) arrayRealVector0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 608 != 0
      openMapRealVector4.ebeMultiply((RealVector) arrayRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8849()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(608, 587, 608);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapMultiply(587);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(608);
      double[] doubleArray0 = new double[2];
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.append(doubleArray0);
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = 0.647354698002225;
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      openMapRealVector0.checkVectorDimensions(608);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector6 = openMapRealVector1.append((RealVector) openMapRealVector4);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(587);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(openMapRealVector7, arrayRealVector0);
      OpenMapRealVector openMapRealVector8 = openMapRealVector3.append((RealVector) arrayRealVector1);
      OpenMapRealVector openMapRealVector9 = openMapRealVector8.mapAdd(13.07);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector8.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 608 != 1,197
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8176()  throws Throwable  {
    try {
      Object object0 = new Object();
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(608, 2040);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0, 608);
      Log log0 = new Log();
      Double double0 = new Double(1254.2878026707506);
      Double double1 = new Double(0.0);
      double double2 = openMapRealVector1.getNorm();
      Double double3 = new Double(224.9);
      Double double4 = new Double(608);
      Double[] doubleArray0 = new Double[1];
      doubleArray0[0] = double3;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      Iterator<RealVector.Entry> iterator0 = openMapRealVector0.iterator();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector0, 2040);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.mapAdd(0.0);
      int int0 = openMapRealVector4.hashCode();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(608);
      openMapRealVector3.setSubVector(1, (RealVector) arrayRealVector0);
      int int1 = 743;
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 608 != 1,216
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6778()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(608, 587, 608);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapMultiply(587);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(608);
      double[] doubleArray0 = new double[18];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = 0.4342944622039795;
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.append((RealVector) openMapRealVector3);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector5.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector3.ebeMultiply((RealVector) openMapRealVector6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9914()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(594, 594, 594);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(594);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeDivide((RealVector) openMapRealVector0);
      openMapRealVector2.unitize();
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.subtract(openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(openMapRealVector3, 594);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(250, 111, 1.0E-12);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9446()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(129, 129, 129);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(129);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.subtract(openMapRealVector0);
      Object object0 = new Object();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector((-562));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9475()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 2300.3059508073;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      RealVector realVector0 = openMapRealVector0.mapDivideToSelf(2300.3059508073);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd((-1.0));
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(551, 1.0E-12);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2 != 551
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4345()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(61, 61, 0);
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = (double) 0;
      doubleArray0[2] = 1.0E-12;
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.append(doubleArray0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(openMapRealVector3, 2390);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector3.ebeMultiply((RealVector) openMapRealVector5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test116()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(110, 110);
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = (double) 110;
      doubleArray0[2] = (double) 110;
      doubleArray0[3] = 1.0E-12;
      doubleArray0[4] = (double) 110;
      doubleArray0[5] = (double) 110;
      doubleArray0[6] = 0.0;
      doubleArray0[7] = (double) 110;
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 110 != 8
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14206()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2);
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (double) 2;
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0, doubleArray0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector1);
      RealVector realVector0 = openMapRealVector0.mapMultiplyToSelf(1493.9526720858);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.append(doubleArray0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 4 != 2
      openMapRealVector2.ebeMultiply(realVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14011()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(1536, 1536, 235.951406);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(1536, 1536);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply_original(arrayRealVector0);
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 235.951406;
      doubleArray0[1] = 1.0E-12;
      Double[] doubleArray1 = new Double[5];
      doubleArray1[0] = (Double) 1.0E-12;
      doubleArray1[1] = (Double) 1.0E-12;
      doubleArray1[2] = (Double) 235.951406;
      doubleArray1[3] = (Double) 1.0E-12;
      Double double0 = Double.valueOf((-0.09782841377787577));
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13165()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(1536, 1536, 235.951406);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(1536);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply_original(arrayRealVector0);
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 235.951406;
      doubleArray0[1] = 1.0E-12;
      Double[] doubleArray1 = new Double[5];
      doubleArray1[0] = (Double) 1.0E-12;
      doubleArray1[1] = (Double) 1.0E-12;
      doubleArray1[2] = (Double) 235.951406;
      doubleArray1[3] = (Double) 1.0E-12;
      Double double0 = Double.valueOf((-0.09782841377787577));
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13891()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(36, 36);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(197);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector0);
      RealVector realVector0 = openMapRealVector1.mapMultiplyToSelf(1.0E-12);
      double[] doubleArray0 = new double[5];
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.append(doubleArray0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 41 != 36
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13861()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2, 2);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0, 2);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(1538);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.mapAdd((-3593.9));
      OpenMapRealVector openMapRealVector4 = (OpenMapRealVector)openMapRealVector1.mapSubtractToSelf((-3593.9));
      double double0 = openMapRealVector4.getL1Distance(openMapRealVector2);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(1538);
      boolean boolean0 = openMapRealVector4.equals(openMapRealVector5);
      Double double1 = new Double(1190.300858225531);
      OpenMapRealVector openMapRealVector6 = (OpenMapRealVector)openMapRealVector1.add((RealVector) openMapRealVector4);
      double double2 = openMapRealVector1.getDistance(openMapRealVector5);
      openMapRealVector2.setSubVector(0, (RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(openMapRealVector0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2 != 4
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13300()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2, 2);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0, 2);
      double double0 = (-3593.9);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(1538);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.mapAdd((-3593.9));
      OpenMapRealVector openMapRealVector4 = (OpenMapRealVector)openMapRealVector1.mapSubtractToSelf((-3593.9));
      double double1 = openMapRealVector4.getL1Distance(openMapRealVector2);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(1538);
      boolean boolean0 = openMapRealVector4.equals(openMapRealVector5);
      Double double2 = new Double(1190.300858225531);
      OpenMapRealVector openMapRealVector6 = (OpenMapRealVector)openMapRealVector1.add((RealVector) openMapRealVector4);
      double double3 = openMapRealVector1.getDistance(openMapRealVector5);
      openMapRealVector2.setSubVector(0, (RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(openMapRealVector0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2 != 4
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12072()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      Double[] doubleArray0 = new Double[8];
      doubleArray0[0] = (Double) 1.0E-12;
      doubleArray0[1] = (Double) 1.0E-12;
      doubleArray0[2] = (Double) 1.0E-12;
      doubleArray0[3] = (Double) 1.0E-12;
      Double double0 = new Double(1087.9011);
      doubleArray0[4] = double0;
      doubleArray0[5] = (Double) 1.0E-12;
      doubleArray0[6] = (Double) 1.0E-12;
      doubleArray0[7] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      Double double1 = Double.valueOf(715.5201);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11806()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(0);
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 3128.6086776240577;
      doubleArray0[2] = 3128.6086776240577;
      doubleArray0[3] = 1.0E-12;
      doubleArray0[6] = 1.0E-12;
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0, false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4360()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(2, 2);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(2, 1.0E-12);
      Double[] doubleArray0 = new Double[2];
      doubleArray0[0] = (Double) 1.0E-12;
      doubleArray0[1] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector((RealVector) openMapRealVector3);
      Object object0 = new Object();
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(25);
      boolean boolean0 = openMapRealVector1.equals(openMapRealVector5);
      Double double0 = new Double((-732.170373479));
      RealVector realVector0 = openMapRealVector3.add((RealVector) openMapRealVector0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2729()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 1.2246467991473532E-16;
      Double[] doubleArray1 = new Double[4];
      doubleArray1[0] = (Double) 1.2246467991473532E-16;
      Double double0 = new Double((double) doubleArray1[0]);
      doubleArray1[1] = double0;
      doubleArray1[2] = (Double) 1.2246467991473532E-16;
      doubleArray1[3] = (Double) 1.2246467991473532E-16;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1, 428.53299050646893);
      openMapRealVector0.set((double) doubleArray1[2]);
      boolean boolean0 = openMapRealVector0.isDefaultValue((double) doubleArray1[0]);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 4 != 0
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1793()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(31);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      int int0 = openMapRealVector1.hashCode();
      int int1 = openMapRealVector0.hashCode();
      openMapRealVector1.set(1095.0);
      double double0 = (-3301.947235);
      boolean boolean0 = openMapRealVector1.isDefaultValue((-3301.947235));
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 0 != 31
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test829()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector((-2809));
      int int0 = openMapRealVector0.hashCode();
      int int1 = openMapRealVector0.hashCode();
      openMapRealVector0.set(1095.0);
      boolean boolean0 = openMapRealVector0.isDefaultValue(1.0E-12);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // -2,809 != 0
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12019()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2);
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (double) 2;
      doubleArray0[1] = (double) 2;
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14925()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 555.1418);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(840.8178);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.copy();
      openMapRealVector1.unitize();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector0, 47);
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.append(openMapRealVector3);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.append((RealVector) openMapRealVector0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14871()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 595.163;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 595.163);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      RealVector realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapSubtractToSelf(595.163);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector2, arrayRealVector0);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector2, arrayRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector3.outerProduct((RealVector) arrayRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) arrayRealVector4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14439()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 5.0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(1002.362970089495);
      ArrayRealVector arrayRealVector0 = (ArrayRealVector)openMapRealVector0.add(doubleArray0);
      openMapRealVector0.checkVectorDimensions(openMapRealVector1);
      openMapRealVector0.set((-0.010714690733195933));
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector1);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector0.outerProduct((RealVector) arrayRealVector0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.append(doubleArray0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 5 != 10
      openMapRealVector2.ebeMultiply((RealVector) arrayRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13973()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 5.0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(1002.362970089495);
      ArrayRealVector arrayRealVector0 = (ArrayRealVector)openMapRealVector0.add(doubleArray0);
      openMapRealVector0.checkVectorDimensions(openMapRealVector1);
      openMapRealVector0.set((-0.010714690733195933));
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.subtract(openMapRealVector0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, openMapRealVector0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector1);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector0.outerProduct((RealVector) arrayRealVector0);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append(doubleArray0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 5 != 10
      openMapRealVector3.ebeMultiply((RealVector) arrayRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12455()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 595.163;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 595.163);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      RealVector realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapSubtractToSelf(595.163);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector2, arrayRealVector0);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector2, arrayRealVector1);
      ArrayRealVector arrayRealVector5 = new ArrayRealVector(arrayRealVector0, arrayRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector3.outerProduct((RealVector) arrayRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) arrayRealVector5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13097()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 595.163;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 595.163);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      RealVector realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapSubtractToSelf(595.163);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      boolean boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector2, arrayRealVector0);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector2, arrayRealVector1);
      ArrayRealVector arrayRealVector5 = new ArrayRealVector(arrayRealVector0, arrayRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector3.outerProduct((RealVector) arrayRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) arrayRealVector5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13322()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 595.163;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 595.163);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      RealVector realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapSubtractToSelf(595.163);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector2, arrayRealVector0);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector2, arrayRealVector1);
      ArrayRealVector arrayRealVector5 = new ArrayRealVector(arrayRealVector0, arrayRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector3.outerProduct((RealVector) arrayRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) arrayRealVector4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15577()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 595.163;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 595.163);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapSubtractToSelf(595.163);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector2, arrayRealVector1);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector0, arrayRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector3.outerProduct((RealVector) arrayRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) arrayRealVector4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7341()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      double[] doubleArray1 = new double[2];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1, (-1726.35204625));
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(1316.0);
      RealVector realVector0 = openMapRealVector1.add((RealVector) openMapRealVector0);
      double double0 = openMapRealVector0.getL1Norm();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray1, doubleArray0);
      Double[] doubleArray2 = new Double[4];
      doubleArray2[0] = (Double) 1.0E-12;
      doubleArray2[1] = (Double) 0.0;
      doubleArray2[2] = (Double) 0.0;
      doubleArray2[3] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray2, (double) doubleArray2[3]);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.new OpenMapSparseIterator();
      RealVector.Entry realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next();
      Iterator<RealVector.Entry> iterator0 = openMapRealVector0.iterator();
      int int0 = 2145682560;
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector2, 2145682560);
      openMapRealVector3.setSubVector(2145682560, (RealVector) openMapRealVector0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(openMapRealVector3);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 4 != 0
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5264()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 5.0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(1002.362970089495);
      openMapRealVector1.unitize();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(2147082461, 7.368E300);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.append((RealVector) openMapRealVector1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3635()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 1517.99218170457);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(0.06666666666666667);
      Double double0 = new Double(995.2991592963);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(doubleArray0, arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector0, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(doubleArray0, arrayRealVector0);
      double[] doubleArray1 = new double[2];
      doubleArray1[0] = 995.2991592963;
      doubleArray1[1] = 1.0E-12;
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(doubleArray1, doubleArray1);
      ArrayRealVector arrayRealVector5 = new ArrayRealVector(arrayRealVector4, arrayRealVector0);
      ArrayRealVector arrayRealVector6 = new ArrayRealVector(openMapRealVector1, arrayRealVector1);
      ArrayRealVector arrayRealVector7 = new ArrayRealVector(arrayRealVector4, arrayRealVector6);
      ArrayRealVector arrayRealVector8 = new ArrayRealVector(arrayRealVector4, arrayRealVector7);
      ArrayRealVector arrayRealVector9 = new ArrayRealVector(arrayRealVector6, arrayRealVector0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 3 != 0
      openMapRealVector1.ebeMultiply((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14188()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 5.0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(5.0);
      openMapRealVector1.unitize();
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.append((RealVector) openMapRealVector0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test120()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 1.0;
      doubleArray0[1] = 92.1;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-431.33741792956187);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, (-431.33741792956187));
      RealVector realVector0 = openMapRealVector0.mapMultiplyToSelf((-431.33741792956187));
      RealVector realVector1 = openMapRealVector0.combineToSelf(0.0952233225107193, (-8.0E298), doubleArray0);
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 1.0;
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply_original(realVector1);
      RealVector realVector2 = openMapRealVector0.projection((RealVector) openMapRealVector1);
      doubleArray1[1] = 0.0;
      double double0 = openMapRealVector1.getNorm();
      doubleArray1[2] = 1.0E-12;
      doubleArray1[3] = (-431.33741792956187);
      doubleArray1[4] = 1.0;
      double double1 = openMapRealVector1.getLInfNorm();
      double[] doubleArray2 = openMapRealVector1.toArray();
      RealMatrix realMatrix0 = openMapRealVector0.outerProduct(doubleArray1);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.subtract(realVector2);
      double double2 = openMapRealVector0.dotProduct(openMapRealVector2);
      RealVector realVector3 = openMapRealVector1.projection(realVector0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 4 != 5
      openMapRealVector0.ebeMultiply(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test106()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      doubleArray0[0] = 2155.7301619175;
      doubleArray0[1] = 413.31634031;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = 0.0;
      doubleArray0[4] = (-2055.0936);
      doubleArray0[5] = 1971.619;
      doubleArray0[6] = 1.0E-9;
      doubleArray0[7] = 2719.653436;
      doubleArray0[8] = (-2675.9124);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 0.0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(2708, 0, (-1.7168146928204135));
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 9 != 2,708
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16243()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      double double0 = openMapRealVector0.getMaxValue();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      openMapRealVector1.set(1597.9168585648492);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      openMapRealVector0.setSubVector(0, (RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector2);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.append((RealVector) arrayRealVector0);
      RealVector realVector0 = openMapRealVector1.projection((RealVector) openMapRealVector2);
      openMapRealVector2.set(441);
      double double1 = openMapRealVector4.getL1Distance(openMapRealVector1);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator1 = openMapRealVector2.new OpenMapSparseIterator();
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.copy();
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.append(doubleArray0);
      openMapRealVector0.set(0.0);
      OpenMapRealVector openMapRealVector7 = openMapRealVector1.append(openMapRealVector2);
      Double double2 = new Double(551.478371926369);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 12 != 6
      openMapRealVector6.ebeMultiply((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16372()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 0.0;
      doubleArray0[0] = (-11.992011487405346);
      doubleArray0[2] = (-1543.326);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      RealVector realVector0 = openMapRealVector0.add((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.mapAdd(0.0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(realVector0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.subtract((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.append(doubleArray0);
      openMapRealVector3.set(1.0E-12);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector((-2366), 2433);
      OpenMapRealVector openMapRealVector7 = openMapRealVector4.ebeMultiply(doubleArray0);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector5.new OpenMapSparseIterator();
      Iterator<RealVector.Entry> iterator0 = openMapRealVector4.sparseIterator();
      Double double0 = new Double(1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18258()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      Double[] doubleArray1 = new Double[7];
      doubleArray1[0] = (Double) 1.0E-12;
      Double double0 = new Double(1597.9168585648492);
      doubleArray1[1] = double0;
      doubleArray1[2] = (Double) 1.0E-12;
      doubleArray1[3] = (Double) 1.0E-12;
      doubleArray1[4] = (Double) 1.0E-12;
      doubleArray1[5] = (Double) 1.0E-12;
      doubleArray1[6] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray1);
      boolean boolean0 = openMapRealVector3.isNaN();
      RealVector realVector0 = openMapRealVector2.add((RealVector) openMapRealVector3);
      double[] doubleArray2 = openMapRealVector1.getData();
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector1.new OpenMapSparseIterator();
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      openMapRealVector4.set((-1505.751));
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector5.ebeMultiply((RealVector) openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17235()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      Double[] doubleArray1 = new Double[7];
      doubleArray1[0] = (Double) 1.0E-12;
      Double double0 = new Double(1597.9168585648492);
      doubleArray1[1] = double0;
      doubleArray1[2] = (Double) 1.0E-12;
      doubleArray1[3] = (Double) 1.0E-12;
      doubleArray1[4] = (Double) 1.0E-12;
      doubleArray1[5] = (Double) 1.0E-12;
      doubleArray1[6] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray1);
      RealVector realVector0 = openMapRealVector2.add((RealVector) openMapRealVector3);
      double[] doubleArray2 = openMapRealVector1.getData();
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector1.new OpenMapSparseIterator();
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      openMapRealVector4.set((-1505.751));
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector5.ebeMultiply((RealVector) openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18041()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = 0.0;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = (-1543.326);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.add((RealVector) openMapRealVector1);
      double[] doubleArray1 = openMapRealVector0.getData();
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      openMapRealVector2.set(0.0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append(doubleArray0);
      openMapRealVector3.checkVectorDimensions(openMapRealVector1);
      openMapRealVector3.set(3086.652);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator1 = openMapRealVector2.new OpenMapSparseIterator();
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.mapAddToSelf((-171.979674884499));
      OpenMapRealVector openMapRealVector6 = openMapRealVector2.copy();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17922()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[4] = 6.283185307179586;
      doubleArray0[2] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapMultiplyToSelf(1282.46494323497);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.add(openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.mapAddToSelf(1282.46494323497);
      int int0 = openMapRealVector3.getMaxIndex();
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.ebeMultiply_original(openMapRealVector2);
      OpenMapRealVector openMapRealVector6 = openMapRealVector5.append((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector7 = openMapRealVector2.subtract((RealVector) openMapRealVector4);
      openMapRealVector1.set(943.3781825838228);
      OpenMapRealVector openMapRealVector8 = openMapRealVector2.subtract(openMapRealVector4);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector8.outerProduct((RealVector) openMapRealVector4);
      OpenMapRealVector openMapRealVector9 = (OpenMapRealVector)openMapRealVector2.add((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector10 = openMapRealVector8.append(doubleArray0);
      OpenMapRealVector openMapRealVector11 = new OpenMapRealVector(1, 1.0E-12);
      boolean boolean0 = openMapRealVector0.isNaN();
      OpenMapRealVector openMapRealVector12 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector13 = (OpenMapRealVector)openMapRealVector2.projection((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector14 = new OpenMapRealVector((RealVector) openMapRealVector8);
      OpenMapRealVector openMapRealVector15 = openMapRealVector14.ebeMultiply((RealVector) openMapRealVector7);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15670()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      double double0 = openMapRealVector0.getMaxValue();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      openMapRealVector1.set(1597.9168585648492);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      openMapRealVector0.setSubVector(0, (RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector2);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.append((RealVector) arrayRealVector0);
      RealVector realVector0 = openMapRealVector1.projection((RealVector) openMapRealVector2);
      openMapRealVector2.set(441);
      double double1 = openMapRealVector4.getL1Distance(openMapRealVector1);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator1 = openMapRealVector2.new OpenMapSparseIterator();
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.copy();
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.append(doubleArray0);
      OpenMapRealVector openMapRealVector7 = openMapRealVector1.append(openMapRealVector2);
      OpenMapRealVector openMapRealVector8 = openMapRealVector2.copy();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4355()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[7];
      Double double0 = new Double(0.0);
      doubleArray0[0] = double0;
      Double double1 = new Double(0.08371849358081818);
      doubleArray0[1] = double1;
      Double double2 = new Double(0.08371849358081818);
      doubleArray0[2] = double2;
      Double double3 = new Double((-551.0696815513096));
      doubleArray0[3] = double3;
      Double double4 = new Double(3296.69746);
      doubleArray0[4] = double4;
      double[] doubleArray1 = new double[4];
      doubleArray1[0] = (double) doubleArray0[4];
      doubleArray1[1] = 0.08371849358081818;
      doubleArray1[2] = 3296.69746;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.append(0.875);
      Gaussian gaussian0 = new Gaussian();
      RealVector realVector0 = openMapRealVector2.mapToSelf(gaussian0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 5 != 4
      openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3694()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(38);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapSubtract((-3940.34558650609));
      double[] doubleArray0 = new double[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1020()  throws Throwable  {
    try {
      Double double0 = new Double(576.191372612);
      int int0 = 22;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(22);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(22);
      double[] doubleArray0 = openMapRealVector0.toArray();
      double double1 = openMapRealVector0.getDistance((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.unitVector();
      boolean boolean0 = openMapRealVector2.isDefaultValue(576.191372612);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector2.ebeMultiply(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8182()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(38);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapSubtract(1.0E-12);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12514()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(62, 62);
      boolean boolean0 = openMapRealVector0.isInfinite();
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(1901.9077742213728);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      Atanh atanh0 = new Atanh();
      RealVector realVector0 = openMapRealVector2.map(atanh0);
      openMapRealVector1.checkVectorDimensions(62);
      double double0 = openMapRealVector2.dotProduct((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.mapAdd(1901.9077742213728);
      double double1 = openMapRealVector3.getLInfNorm();
      double double2 = openMapRealVector3.getLInfDistance((RealVector) openMapRealVector2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12483()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(62, 62);
      boolean boolean0 = openMapRealVector0.isNaN();
      double[] doubleArray0 = openMapRealVector0.getData();
      Double double0 = new Double(62);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(1899.3135653851639);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5060()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(62, 62);
      boolean boolean0 = openMapRealVector0.isNaN();
      double[] doubleArray0 = openMapRealVector0.getData();
      openMapRealVector0.setSubVector(0, doubleArray0);
      double double0 = openMapRealVector0.dotProduct(openMapRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(1899.428227707);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0, 0.15);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8890()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(932);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 0 != 932
      openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16026()  throws Throwable  {
    try {
      Double double0 = new Double(0.0);
      Double double1 = new Double((-566.0));
      Double double2 = new Double(1.0E-12);
      Double double3 = new Double(1.0E-12);
      Double double4 = new Double(551.9581850479);
      Double double5 = new Double(1.0E-12);
      Double[] doubleArray0 = new Double[7];
      doubleArray0[0] = double5;
      doubleArray0[1] = double1;
      Double double6 = new Double(2456.5318);
      doubleArray0[2] = double6;
      doubleArray0[3] = double2;
      doubleArray0[4] = double4;
      doubleArray0[5] = double2;
      Double double7 = Double.valueOf(2453.9941);
      doubleArray0[6] = double7;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(Integer.MAX_VALUE);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      double double8 = openMapRealVector0.getDistance(openMapRealVector2);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15973()  throws Throwable  {
    try {
      Double double0 = new Double(0.0);
      Double double1 = new Double((-566.0));
      Double double2 = new Double(1.0E-12);
      Double double3 = new Double(1.0E-12);
      Double double4 = new Double(551.9581850479);
      Double double5 = new Double(1.0E-12);
      Double[] doubleArray0 = new Double[7];
      doubleArray0[0] = double5;
      doubleArray0[1] = double1;
      Double double6 = new Double(2456.5318);
      doubleArray0[2] = double6;
      doubleArray0[3] = double2;
      doubleArray0[4] = double4;
      doubleArray0[5] = double2;
      Double double7 = Double.valueOf(2453.9941);
      doubleArray0[6] = double7;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      int int0 = openMapRealVector0.getMaxIndex();
      openMapRealVector1.unitize();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14135()  throws Throwable  {
    try {
      Double double0 = new Double(0.0);
      Double double1 = new Double((-566.0));
      Double double2 = new Double(1.0E-12);
      Double double3 = new Double(1.0E-12);
      Double double4 = new Double(551.9581850479);
      Double double5 = new Double(1.0E-12);
      Double[] doubleArray0 = new Double[7];
      doubleArray0[0] = double5;
      doubleArray0[1] = double1;
      Double double6 = new Double(2456.5318);
      doubleArray0[2] = double6;
      doubleArray0[3] = double2;
      doubleArray0[4] = double4;
      doubleArray0[5] = double2;
      Double double7 = Double.valueOf(2453.9941);
      doubleArray0[6] = double7;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      int int0 = openMapRealVector0.hashCode();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.subtract((RealVector) openMapRealVector0);
      double[] doubleArray1 = new double[9];
      doubleArray1[0] = 1.0E-12;
      doubleArray1[1] = 1.0E-12;
      doubleArray1[2] = 1.0E-12;
      doubleArray1[3] = 2456.5318;
      doubleArray1[4] = 2453.9941;
      doubleArray1[5] = 551.9581850479;
      doubleArray1[6] = 1.0E-12;
      doubleArray1[7] = 1.0E-12;
      doubleArray1[8] = (double) doubleArray0[0];
      RealMatrix realMatrix0 = openMapRealVector0.outerProduct(doubleArray1);
      double double8 = openMapRealVector1.dotProduct(openMapRealVector0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3461()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 720.8381054251839;
      Double double0 = new Double(4907.3273774027);
      Double double1 = new Double(720.8381054251839);
      Double double2 = new Double(600.0);
      Double double3 = new Double(720.8381054251839);
      Double double4 = new Double(600.0);
      Double[] doubleArray1 = new Double[7];
      doubleArray1[0] = double1;
      doubleArray1[1] = double2;
      doubleArray1[2] = double3;
      doubleArray1[3] = double1;
      doubleArray1[4] = double1;
      doubleArray1[5] = double2;
      doubleArray1[6] = double4;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1);
      RealVector realVector0 = openMapRealVector0.mapSubtract((double) doubleArray1[2]);
      RealMatrix realMatrix0 = openMapRealVector0.outerProduct(doubleArray0);
      double double5 = openMapRealVector0.cosine(realVector0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray1, (-1505.0));
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply(realVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3023()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      double double0 = 720.8381054251839;
      doubleArray0[0] = 720.8381054251839;
      Double double1 = new Double(4907.3273774027);
      Double double2 = new Double(1.0E-12);
      Double double3 = new Double(720.8381054251839);
      Double[] doubleArray1 = new Double[0];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1, 1.0);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(doubleArray0, arrayRealVector1);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector2);
      double[] doubleArray2 = openMapRealVector1.toArray();
      RealVector realVector0 = openMapRealVector1.combineToSelf(1.0E-12, 0.0, (RealVector) arrayRealVector2);
      boolean boolean0 = openMapRealVector1.isInfinite();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 4 != 0
      arrayRealVector2.ebeMultiply((RealVector) arrayRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15412()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      Double[] doubleArray0 = new Double[4];
      doubleArray0[0] = (Double) 1.0E-12;
      doubleArray0[1] = (Double) 1.0E-12;
      doubleArray0[2] = (Double) 1.0E-12;
      doubleArray0[3] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector0);
      int int0 = openMapRealVector2.hashCode();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector2.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8351()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 31.9884537;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-2208.13735967);
      doubleArray0[6] = 68.77;
      doubleArray0[5] = 0.0;
      doubleArray0[6] = 5513.807168514966;
      doubleArray0[7] = (-513.0674509155587);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.map(sinc0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector1.add((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0, 835.652);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.subtract((RealVector) openMapRealVector3);
      int int0 = openMapRealVector3.getDimension();
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.ebeDivide(doubleArray0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.append(openMapRealVector0);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(openMapRealVector5, 8);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector1.ebeMultiply(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6241()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 31.9884537;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-2208.13735967);
      doubleArray0[6] = 68.77;
      doubleArray0[5] = 0.0;
      doubleArray0[6] = 5513.807168514966;
      doubleArray0[7] = (-503.8260805925833);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      Sinc sinc0 = new Sinc();
      RealVector realVector0 = openMapRealVector0.map(sinc0);
      RealVector realVector1 = realVector0.add((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0, 835.652);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.subtract((RealVector) openMapRealVector1);
      int int0 = openMapRealVector1.getDimension();
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeDivide(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.subtract(realVector0);
      int int1 = openMapRealVector1.getDimension();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector4.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7888()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 31.9884537;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-2208.13735967);
      doubleArray0[4] = 68.77;
      doubleArray0[5] = 0.0;
      doubleArray0[6] = 5513.807168514966;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.map(sinc0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapMultiply(0.0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0, 1.0E-12);
      double double0 = openMapRealVector2.getDistance((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.subtract((RealVector) openMapRealVector3);
      int int0 = openMapRealVector4.getDimension();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4901()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 31.9884537;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-2208.13735967);
      doubleArray0[4] = 68.77;
      doubleArray0[5] = 0.0;
      doubleArray0[6] = 5513.807168514966;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.map(sinc0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapMultiply(0.0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0, 1.0E-12);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.subtract((RealVector) openMapRealVector3);
      int int0 = openMapRealVector4.getDimension();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3661()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 31.9884537;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-2208.13735967);
      doubleArray0[6] = 68.77;
      doubleArray0[5] = 0.0;
      doubleArray0[6] = 5513.807168514966;
      doubleArray0[7] = (-503.8260805925833);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.map(sinc0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0, 835.652);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.subtract((RealVector) openMapRealVector2);
      int int0 = openMapRealVector2.getDimension();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8636()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector0.ebeMultiply((RealVector) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21478()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 2204.68;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 2204.68);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      RealVector realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0);
      boolean boolean0 = openMapRealVector0.equals(openMapRealVector1);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector2.add((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.append(doubleArray0);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(openMapRealVector1);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, openMapRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector1, openMapRealVector2);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector3);
      ArrayRealVector arrayRealVector5 = new ArrayRealVector(arrayRealVector4, false);
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.append((RealVector) arrayRealVector3);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 8 != 2
      openMapRealVector6.ebeMultiply((RealVector) openMapRealVector5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22139()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = 1.0E-12;
      doubleArray0[2] = 1.0E-12;
      doubleArray0[3] = 1.0E-12;
      doubleArray0[5] = 1652.8189512879076;
      Double[] doubleArray1 = new Double[2];
      Double double0 = new Double(2639.997755705);
      doubleArray1[0] = double0;
      doubleArray1[1] = (Double) 1.0E-12;
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray1);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(openMapRealVector0, arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector2);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector3, false);
      int int0 = arrayRealVector4.getMinIndex();
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) arrayRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20395()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = 1.0E-12;
      doubleArray0[2] = 1.0E-12;
      doubleArray0[3] = 1.0E-12;
      doubleArray0[5] = 1652.8189512879076;
      Double[] doubleArray1 = new Double[2];
      Double double0 = new Double(2639.997755705);
      doubleArray1[0] = double0;
      doubleArray1[1] = (Double) 1.0E-12;
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(openMapRealVector0, arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector2);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector3, false);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector4);
      arrayRealVector3.checkVectorDimensions(arrayRealVector2);
      RealVector realVector0 = openMapRealVector1.add(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) arrayRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20364()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = 1.0E-12;
      doubleArray0[2] = 1.0E-12;
      doubleArray0[3] = 1.0E-12;
      doubleArray0[5] = 1652.8189512879076;
      Double[] doubleArray1 = new Double[2];
      Double double0 = new Double(2639.997755705);
      doubleArray1[0] = double0;
      doubleArray1[1] = (Double) 1.0E-12;
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray1);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(openMapRealVector0, arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector2);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector3, false);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) arrayRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21351()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 0.011185636328051302;
      doubleArray0[1] = 2204.68;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 2204.68);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0);
      boolean boolean0 = openMapRealVector0.equals(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = (OpenMapRealVector)openMapRealVector3.add((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector3.append(doubleArray0);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(openMapRealVector1);
      OpenMapRealVector openMapRealVector7 = openMapRealVector6.ebeMultiply((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector8 = openMapRealVector2.append(doubleArray0);
      OpenMapRealVector openMapRealVector9 = new OpenMapRealVector((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector10 = new OpenMapRealVector(openMapRealVector9);
      double[] doubleArray1 = openMapRealVector10.toArray();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector4.ebeMultiply((RealVector) openMapRealVector10);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19510()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[2] = 1.0E-12;
      doubleArray0[3] = 1.0E-12;
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2254()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = 2204.68;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 2204.68);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0);
      boolean boolean0 = openMapRealVector0.equals(openMapRealVector1);
      double double0 = openMapRealVector0.getDistance(doubleArray0);
      double double1 = openMapRealVector0.getDistance(doubleArray0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.copy();
      int int0 = openMapRealVector0.hashCode();
      double double2 = openMapRealVector3.getL1Distance(doubleArray0);
      double[] doubleArray1 = openMapRealVector0.toArray();
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.ebeDivide(doubleArray1);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(openMapRealVector0);
      double double3 = openMapRealVector4.dotProduct(openMapRealVector1);
      Inverse inverse0 = new Inverse();
      OpenMapRealVector openMapRealVector6 = (OpenMapRealVector)openMapRealVector1.map(inverse0);
      openMapRealVector1.set(0.087);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72()  throws Throwable  {
    try {
      int int0 = 2111;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2111, 2111);
      int int1 = 171;
      Double[] doubleArray0 = new Double[2];
      doubleArray0[0] = (Double) 1.0E-12;
      doubleArray0[1] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append(1854.5566);
      int int2 = 210;
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2,112 != 2,111
      openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16391()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[12];
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(arrayRealVector0);
      openMapRealVector0.set((-1592.3011819524932));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16829()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (-1.0);
      doubleArray0[1] = (-1.0);
      doubleArray0[2] = (-1439.7449018638324);
      doubleArray0[3] = (-866.5142581380591);
      doubleArray0[4] = 0.0;
      doubleArray0[5] = 2282.75;
      doubleArray0[6] = (-120.858);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      double double0 = openMapRealVector1.dotProduct(openMapRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.unitVector();
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.append(0.0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector4.ebeMultiply_original(openMapRealVector0);
      double double1 = openMapRealVector6.dotProduct((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector7 = openMapRealVector0.copy();
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.new OpenMapSparseIterator();
      RealVector.Entry realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next();
      RealVector realVector0 = openMapRealVector1.mapMultiply((-866.5142581380591));
      OpenMapRealVector openMapRealVector8 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector7);
      RealVector realVector1 = openMapRealVector8.combine(1.0E-12, (-1864.5), (RealVector) openMapRealVector2);
      double double2 = openMapRealVector7.getMaxValue();
      openMapRealVector3.checkIndex(0);
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      boolean boolean1 = openMapRealVector7.isInfinite();
      RealVector realVector2 = openMapRealVector4.add((RealVector) openMapRealVector1);
      double double3 = openMapRealVector1.getLInfDistance((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector9 = openMapRealVector0.ebeDivide(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply(realVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16421()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (-1.0);
      doubleArray0[1] = (-1.0);
      doubleArray0[2] = (-1439.7449018638324);
      doubleArray0[3] = (-866.51426);
      doubleArray0[4] = 0.0;
      doubleArray0[5] = 2282.75;
      doubleArray0[6] = (-120.858);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      double double0 = openMapRealVector1.dotProduct(openMapRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.unitVector();
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector4.ebeMultiply_original(openMapRealVector0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector5.subtract((RealVector) openMapRealVector3);
      double double1 = openMapRealVector5.dotProduct((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector7 = openMapRealVector0.copy();
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.new OpenMapSparseIterator();
      openMapRealVector1.setSubVector(0, (RealVector) openMapRealVector7);
      RealVector.Entry realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next();
      RealVector realVector0 = openMapRealVector1.mapMultiply((-866.51426));
      OpenMapRealVector openMapRealVector8 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector7);
      double double2 = openMapRealVector7.getMaxValue();
      openMapRealVector3.checkIndex(0);
      boolean boolean0 = openMapRealVector7.isInfinite();
      double double3 = openMapRealVector3.getL1Norm();
      RealVector realVector1 = openMapRealVector4.add((RealVector) openMapRealVector1);
      double double4 = openMapRealVector1.getLInfDistance((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector9 = openMapRealVector0.ebeDivide(doubleArray0);
      OpenMapRealVector openMapRealVector10 = openMapRealVector3.append(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply(realVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16162()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (-1.0);
      doubleArray0[1] = (-1.0);
      doubleArray0[2] = (-1439.7449018638324);
      doubleArray0[3] = (-866.5142581380591);
      doubleArray0[4] = 0.0;
      doubleArray0[5] = 2282.75;
      doubleArray0[6] = (-120.858);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      double double0 = openMapRealVector1.dotProduct(openMapRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.unitVector();
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.append(0.0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector4.ebeMultiply_original(openMapRealVector0);
      double double1 = openMapRealVector6.dotProduct((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector7 = openMapRealVector0.copy();
      RealVector realVector0 = openMapRealVector7.combineToSelf(7.549789948768648E-8, (-120.858), (RealVector) openMapRealVector1);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.new OpenMapSparseIterator();
      RealVector.Entry realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next();
      RealVector realVector1 = openMapRealVector1.mapMultiply((-866.5142581380591));
      OpenMapRealVector openMapRealVector8 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector7);
      double double2 = openMapRealVector7.getMaxValue();
      openMapRealVector3.checkIndex(0);
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      boolean boolean1 = openMapRealVector7.isInfinite();
      RealVector realVector2 = openMapRealVector4.add((RealVector) openMapRealVector1);
      double double3 = openMapRealVector1.getLInfDistance((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector9 = openMapRealVector0.ebeDivide(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply(realVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3942()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[18];
      doubleArray0[0] = 4.449022482034839E9;
      doubleArray0[1] = 8.809944349796622;
      doubleArray0[2] = 0.9996950644069149;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 8.809944349796622);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapSubtract(0.9996950644069149);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector0.mapDivideToSelf(8.809944349796622);
      double double0 = openMapRealVector2.getLInfDistance((RealVector) openMapRealVector0);
      openMapRealVector0.unitize();
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.add(openMapRealVector3);
      openMapRealVector2.checkVectorDimensions(openMapRealVector0);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector1.new OpenMapSparseIterator();
      boolean boolean0 = openMapRealVector2.isNaN();
      OpenMapRealVector openMapRealVector5 = (OpenMapRealVector)openMapRealVector0.mapMultiplyToSelf((-11.579929889));
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.subtract(openMapRealVector5);
      Sigmoid sigmoid0 = new Sigmoid(1.0E-12, 0.9996950644069149);
      UnivariateRealFunction univariateRealFunction0 = sigmoid0.derivative();
      OpenMapRealVector openMapRealVector7 = (OpenMapRealVector)openMapRealVector0.mapToSelf(univariateRealFunction0);
      OpenMapRealVector openMapRealVector8 = openMapRealVector0.ebeDivide(doubleArray0);
      OpenMapRealVector openMapRealVector9 = openMapRealVector8.mapAddToSelf(271);
      double double1 = openMapRealVector2.dotProduct(openMapRealVector0);
      OpenMapRealVector openMapRealVector10 = openMapRealVector0.projection(doubleArray0);
      double double2 = openMapRealVector10.getDistance(doubleArray0);
      int int0 = openMapRealVector10.hashCode();
      OpenMapRealVector openMapRealVector11 = new OpenMapRealVector(271, 293, 293);
      double double3 = openMapRealVector9.getDistance(openMapRealVector11);
      OpenMapRealVector openMapRealVector12 = (OpenMapRealVector)openMapRealVector8.projection((RealVector) openMapRealVector9);
      OpenMapRealVector openMapRealVector13 = openMapRealVector8.add(openMapRealVector2);
      boolean boolean1 = openMapRealVector9.isInfinite();
      double[] doubleArray1 = openMapRealVector0.toArray();
      double double4 = openMapRealVector13.dotProduct(openMapRealVector0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector9.ebeMultiply((RealVector) openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2233()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (-1.0);
      doubleArray0[1] = 0.0;
      doubleArray0[2] = (-1439.7449018638324);
      doubleArray0[3] = (-866.5142581380591);
      doubleArray0[4] = 0.0;
      doubleArray0[5] = 2282.753399819889;
      doubleArray0[6] = (-120.858);
      doubleArray0[7] = (-1644.7057097472);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      double double0 = openMapRealVector1.dotProduct(openMapRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.unitVector();
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector4.ebeMultiply_original(openMapRealVector0);
      double double1 = openMapRealVector5.dotProduct((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector0.copy();
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.new OpenMapSparseIterator();
      openMapRealVector1.setSubVector(0, (RealVector) openMapRealVector6);
      RealVector.Entry realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next();
      double double2 = openMapRealVector6.getMaxValue();
      openMapRealVector3.checkIndex(0);
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      boolean boolean1 = openMapRealVector6.isInfinite();
      RealVector realVector0 = openMapRealVector4.add((RealVector) openMapRealVector1);
      double double3 = openMapRealVector1.getLInfDistance((RealVector) openMapRealVector3);
      double double4 = openMapRealVector0.getEntry(0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector1.ebeMultiply(realVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19505_dup1()  throws Throwable  {
    try {
      Double double0 = new Double((-1603.67796857));
      Double[] doubleArray0 = new Double[5];
      doubleArray0[0] = double0;
      doubleArray0[1] = doubleArray0[0];
      doubleArray0[2] = double0;
      doubleArray0[3] = double0;
      doubleArray0[4] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 1.997844754509471E-9);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, false);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
      RealVector realVector0 = openMapRealVector1.add((RealVector) openMapRealVector0);
      boolean boolean0 = openMapRealVector1.isNaN();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.mapAdd((-1603.67796857));
      OpenMapRealVector openMapRealVector4 = (OpenMapRealVector)openMapRealVector0.add((RealVector) openMapRealVector2);
      double[] doubleArray1 = new double[9];
      doubleArray1[0] = 1.0E-12;
      doubleArray1[1] = (-350.2);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray0, 1.0E-12);
      OpenMapRealVector openMapRealVector6 = openMapRealVector2.subtract((RealVector) openMapRealVector1);
      double[] doubleArray2 = new double[4];
      doubleArray2[0] = (-350.2);
      doubleArray2[1] = 1.0E-12;
      doubleArray1[8] = 1.0E-12;
      doubleArray2[3] = 1814.0758;
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(doubleArray2, (-350.2));
      double double1 = openMapRealVector7.getLInfDistance(doubleArray2);
      OpenMapRealVector openMapRealVector8 = openMapRealVector4.append((RealVector) openMapRealVector7);
      int int0 = openMapRealVector8.hashCode();
      OpenMapRealVector openMapRealVector9 = new OpenMapRealVector((-1252));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      openMapRealVector0.ebeMultiply((RealVector) openMapRealVector6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}