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

public class PassingTests {

public void test3065()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(938);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      double double0 = openMapRealVector0.getDistance(openMapRealVector1);
      RealVector realVector0 = openMapRealVector1.combineToSelf((double) 938, 1342.8280608039427, (RealVector) openMapRealVector0);
      int int0 = openMapRealVector0.hashCode();
      Double[] doubleArray0 = new Double[1];
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector1);
      openMapRealVector1.set(1.0E-12);
      double double1 = OpenMapRealVector.DEFAULT_ZERO_TOLERANCE;
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.append(14.0);
      Object object0 = new Object();
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(openMapRealVector2);
      Object object1 = new Object();
      boolean boolean0 = openMapRealVector0.equals(object1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (938)
      openMapRealVector1.checkIndex(938);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8765()  throws Throwable  {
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
      doubleArray0[5] = double3;
      Double double5 = new Double((double) doubleArray0[5]);
      doubleArray0[6] = double5;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(0);
      openMapRealVector0.unitize();
      RealMatrix realMatrix0 = openMapRealVector0.outerProduct((RealVector) openMapRealVector1);
      double[] doubleArray1 = new double[9];
      doubleArray1[0] = (-1.0);
      doubleArray1[1] = 718.0;
      doubleArray1[2] = (double) doubleArray0[2];
      doubleArray1[3] = 1.0E-12;
      doubleArray1[4] = (double) 0;
      doubleArray1[5] = (double) doubleArray0[4];
      doubleArray1[6] = 1.0;
      doubleArray1[3] = (double) doubleArray0[5];
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray1);
      boolean boolean0 = openMapRealVector1.isDefaultValue((double) doubleArray0[6]);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 7 != 9
      openMapRealVector1.ebeDivide((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6213()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(124);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapSubtract((-1420.3111));
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapSubtractToSelf(1.0);
      Ulp ulp0 = new Ulp();
      double[] doubleArray0 = openMapRealVector1.toArray();
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector1.map(ulp0);
      openMapRealVector0.set(0.0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.ebeDivide(doubleArray0);
      // Undeclared exception: org.apache.commons.math.exception.MathArithmeticException
      // zero norm
      openMapRealVector4.cosine(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4645()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[2];
      Double double0 = new Double(0.0);
      doubleArray0[0] = double0;
      Double double1 = new Double((double) doubleArray0[0]);
      doubleArray0[1] = double1;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, (double) doubleArray0[0]);
      double[] doubleArray1 = openMapRealVector0.toArray();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.add(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.append((RealVector) openMapRealVector1);
      openMapRealVector_OpenMapEntry0.setIndex(1067);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getValue();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test507()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[2];
      Double double0 = new Double(0.0);
      doubleArray0[0] = double0;
      Double double1 = new Double((double) doubleArray0[0]);
      doubleArray0[1] = double1;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, (double) doubleArray0[0]);
      double[] doubleArray1 = openMapRealVector0.toArray();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.add(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getValue();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7674()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(32, 587, 32);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapMultiply(587);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(32);
      double double0 = openMapRealVector2.getDistance(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector2.combineToSelf((double) 32, 1.8046576215357955, (RealVector) openMapRealVector1);
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 2702.66;
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append(doubleArray0);
      Double[] doubleArray1 = new Double[8];
      doubleArray1[0] = (Double) 2702.66;
      doubleArray1[1] = (Double) 1.0E-12;
      doubleArray1[2] = (Double) 1.0E-12;
      doubleArray1[3] = (Double) 1.0E-12;
      doubleArray1[4] = (Double) 2702.66;
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
      OpenIntToDoubleHashMap.Iterator openIntToDoubleHashMap_Iterator0 = null;
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector6.new OpenMapSparseIterator();
      // Undeclared exception: java.lang.UnsupportedOperationException
      // Not supported
      openMapRealVector_OpenMapSparseIterator0.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6163()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(32, 587, 32);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapMultiply(587);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(32);
      double double0 = openMapRealVector2.getDistance(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector2.combineToSelf((double) 32, 1.8046576215357955, (RealVector) openMapRealVector1);
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 2702.66;
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append(doubleArray0);
      openMapRealVector4.setEntry(32, 61.0);
      Double[] doubleArray1 = new Double[8];
      doubleArray1[0] = (Double) 2702.66;
      doubleArray1[1] = (Double) 1.0E-12;
      doubleArray1[2] = (Double) 1.0E-12;
      doubleArray1[3] = (Double) 1.0E-12;
      doubleArray1[4] = (Double) 2702.66;
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
      OpenIntToDoubleHashMap.Iterator openIntToDoubleHashMap_Iterator0 = null;
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector1.new OpenMapEntry(openIntToDoubleHashMap_Iterator0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry1 = openMapRealVector2.new OpenMapEntry(openIntToDoubleHashMap_Iterator0);
      double double1 = (-3342.05069879);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.setValue(double1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8972()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 2300.3059508073;
      doubleArray0[1] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      RealMatrix realMatrix0 = openMapRealVector0.outerProduct(doubleArray0);
      boolean boolean0 = openMapRealVector1.isInfinite();
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply_original(openMapRealVector1);
      double double0 = openMapRealVector0.getL1Norm();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.append((RealVector) openMapRealVector1);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector7 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector6);
      OpenMapRealVector openMapRealVector8 = new OpenMapRealVector(1, 1, 1);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2 != 1
      openMapRealVector6.add((RealVector) openMapRealVector8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5906()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(608, 587, 608);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapMultiply(587);
      Double double0 = new Double(587);
      Double[] doubleArray0 = new Double[9];
      doubleArray0[0] = double0;
      doubleArray0[1] = (Double) 1.0E-12;
      doubleArray0[2] = (Double) 1.0E-12;
      doubleArray0[3] = (Double) 1.0E-12;
      doubleArray0[4] = (Double) 1.0E-12;
      Double double1 = new Double(587);
      doubleArray0[5] = double1;
      doubleArray0[6] = (Double) 1.0E-12;
      doubleArray0[7] = double0;
      doubleArray0[8] = double0;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0, (-0.09088450866185192));
      int int0 = openMapRealVector2.hashCode();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = (OpenMapRealVector)openMapRealVector3.mapSubtractToSelf(1.0E-12);
      double[] doubleArray1 = new double[1];
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.append(doubleArray1);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(openMapRealVector1, 286);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector8 = (OpenMapRealVector)openMapRealVector3.projection((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector9 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector4);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector9.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry1 = openMapRealVector3.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry1.setValue((double) doubleArray0[4]);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9178()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(111, 178912612, (-416.01717667601105));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7752()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 2300.3059508073;
      doubleArray0[1] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      boolean boolean0 = openMapRealVector1.isInfinite();
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply_original(openMapRealVector1);
      double double0 = openMapRealVector0.getL1Norm();
      Iterator<RealVector.Entry> iterator0 = openMapRealVector2.sparseIterator();
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.new OpenMapSparseIterator();
      RealVector realVector0 = openMapRealVector1.mapSubtract(1.0E-12);
      RealVector.Entry realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next();
      boolean boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      Iterator<RealVector.Entry> iterator1 = openMapRealVector3.iterator();
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector3.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.setValue(1.0E-12);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4644()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(608, 587, 608);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapMultiply(587);
      Double double0 = new Double(587);
      Double[] doubleArray0 = new Double[9];
      doubleArray0[0] = double0;
      doubleArray0[1] = (Double) 1.0E-12;
      doubleArray0[2] = (Double) 1.0E-12;
      doubleArray0[3] = (Double) 1.0E-12;
      doubleArray0[4] = (Double) 1.0E-12;
      Double double1 = new Double(587);
      doubleArray0[5] = double1;
      doubleArray0[6] = (Double) 1.0E-12;
      doubleArray0[7] = double0;
      doubleArray0[8] = double0;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0, (-0.09088450866185192));
      int int0 = openMapRealVector2.hashCode();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = (OpenMapRealVector)openMapRealVector3.mapSubtractToSelf(1.0E-12);
      double[] doubleArray1 = new double[1];
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.append(doubleArray1);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(openMapRealVector1, 286);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector8 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector4);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector8.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry1 = openMapRealVector3.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry1.setValue((double) doubleArray0[4]);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2845()  throws Throwable  {
    try {
      OpenIntToDoubleHashMap openIntToDoubleHashMap0 = new OpenIntToDoubleHashMap();
      OpenIntToDoubleHashMap openIntToDoubleHashMap1 = new OpenIntToDoubleHashMap();
      double double0 = openIntToDoubleHashMap1.put(250, 0.0);
      OpenIntToDoubleHashMap.Iterator openIntToDoubleHashMap_Iterator0 = openIntToDoubleHashMap0.iterator();
      double double1 = openIntToDoubleHashMap1.put(0, 1.3142483127013853);
      double double2 = openIntToDoubleHashMap1.remove(0);
      OpenIntToDoubleHashMap.Iterator openIntToDoubleHashMap_Iterator1 = openIntToDoubleHashMap1.iterator();
      OpenIntToDoubleHashMap openIntToDoubleHashMap2 = new OpenIntToDoubleHashMap();
      double double3 = openIntToDoubleHashMap2.put(111, Double.NaN);
      OpenIntToDoubleHashMap openIntToDoubleHashMap3 = new OpenIntToDoubleHashMap(250);
      double double4 = openIntToDoubleHashMap3.remove(0);
      double double5 = openIntToDoubleHashMap2.get(111);
      OpenIntToDoubleHashMap openIntToDoubleHashMap4 = new OpenIntToDoubleHashMap((-802.4773691));
      OpenIntToDoubleHashMap openIntToDoubleHashMap5 = new OpenIntToDoubleHashMap(351.54032);
      OpenIntToDoubleHashMap openIntToDoubleHashMap6 = new OpenIntToDoubleHashMap(Double.NaN);
      boolean boolean0 = openIntToDoubleHashMap6.containsKey(250);
      openIntToDoubleHashMap_Iterator1.advance();
      Double[] doubleArray0 = new Double[3];
      Double double6 = new Double(250);
      doubleArray0[0] = double6;
      Double double7 = new Double((-3797.1));
      doubleArray0[1] = double7;
      Double double8 = new Double(Double.NaN);
      doubleArray0[2] = double8;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry(openIntToDoubleHashMap_Iterator0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry1 = openMapRealVector0.new OpenMapEntry(openIntToDoubleHashMap_Iterator1);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$7
      // iterator exhausted
      openMapRealVector_OpenMapEntry0.setValue((-802.4773691));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2519()  throws Throwable  {
    try {
      Object object0 = new Object();
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(608, 608);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0, 608);
      Log log0 = new Log();
      RealVector realVector0 = openMapRealVector0.mapToSelf(log0);
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 608;
      doubleArray0[1] = (-1275.924278561);
      doubleArray0[2] = (double) 2040;
      doubleArray0[3] = 1.0E-12;
      doubleArray0[4] = (double) 2040;
      doubleArray0[5] = 1.0E-12;
      doubleArray0[6] = 1.0E-12;
      doubleArray0[7] = 1.0E-12;
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.append(doubleArray0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector0, 286);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.ebeMultiply(realVector0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector4.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry1 = openMapRealVector5.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry1.setValue((-3342.05069879));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1838()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(2);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(2, 2);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(2, 2008);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector((RealVector) openMapRealVector1);
      Object object0 = new Object();
      boolean boolean0 = openMapRealVector3.equals(object0);
      Double double0 = new Double((-3593.9));
      RealVector realVector0 = openMapRealVector0.add((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.ebeMultiply(realVector0);
      OpenMapRealVector openMapRealVector5 = openMapRealVector3.copy();
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[1] = 1.0E-12;
      doubleArray0[2] = 1.0E-12;
      doubleArray0[3] = (-3593.9);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(doubleArray0, 0.3333333134651184);
      boolean boolean1 = openMapRealVector6.isInfinite();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (-2,146,193,608)
      openMapRealVector1.setSubVector((-2146193608), realVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14732()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 595.163;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 2051.0346);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(32);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.mapAddToSelf(1.0E-12);
      openMapRealVector2.unitize();
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector((-1869), 1.0E-12);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.append((RealVector) openMapRealVector2);
      openMapRealVector4.setSubVector(32, doubleArray0);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector((RealVector) openMapRealVector4);
      OpenMapRealVector openMapRealVector6 = openMapRealVector4.ebeMultiply((RealVector) openMapRealVector5);
      OpenMapRealVector openMapRealVector7 = openMapRealVector4.ebeMultiply_original(openMapRealVector5);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 32 != 5
      openMapRealVector2.add((RealVector) openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12611()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 595.163;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 595.163);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      RealVector realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapSubtractToSelf(595.163);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.mapAdd(608.7792565984);
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector();
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, doubleArray0);
      ArrayRealVector arrayRealVector3 = new ArrayRealVector(arrayRealVector2, arrayRealVector0);
      ArrayRealVector arrayRealVector4 = new ArrayRealVector(arrayRealVector2, arrayRealVector1);
      ArrayRealVector arrayRealVector5 = new ArrayRealVector(arrayRealVector0, arrayRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector4.outerProduct((RealVector) arrayRealVector2);
      OpenMapRealVector openMapRealVector5 = openMapRealVector4.append(doubleArray0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (263)
      openMapRealVector2.setSubVector(263, (RealVector) arrayRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6079()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[1] = 92.1;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 92.1);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.combineToSelf(0.0, (-8.0E298), doubleArray0);
      ArrayRealVector arrayRealVector0 = (ArrayRealVector)openMapRealVector1.add(doubleArray0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(doubleArray0, arrayRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) arrayRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.add(openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(openMapRealVector3);
      openMapRealVector4.set(1.0E-12);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(openMapRealVector2, (-1626));
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(12, (-450), 1.0E-12);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // -1,622 != 12
      openMapRealVector5.subtract(openMapRealVector6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2503()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      double[] doubleArray1 = new double[2];
      doubleArray1[0] = (-1.0);
      doubleArray1[1] = (-1.0);
      double double0 = (-1726.35204625);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1, (-1726.35204625));
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(1316.0);
      RealVector realVector0 = openMapRealVector1.add((RealVector) openMapRealVector0);
      double double1 = openMapRealVector0.getL1Norm();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray1, doubleArray0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, doubleArray1);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2 != 8
      openMapRealVector0.projection(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1571()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[15];
      doubleArray0[0] = 1.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-431.33741792956187);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, (-431.33741792956187));
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapMultiplyToSelf((-431.33741792956187));
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.combineToSelf(0.0952233225107193, (-8.0E298), doubleArray0);
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 1.0;
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply_original(openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = (OpenMapRealVector)openMapRealVector0.projection((RealVector) openMapRealVector3);
      doubleArray1[1] = 0.0;
      double double0 = openMapRealVector3.getNorm();
      int int0 = 31;
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(31, 13, 1971.619);
      OpenMapRealVector openMapRealVector6 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(13, 31);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (-906)
      openMapRealVector6.getSubVector((-906), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1221()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(0, 1559, (-1945.12178735));
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (0)
      openMapRealVector2.checkIndex(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18677()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.subtract(openMapRealVector0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.add(openMapRealVector3);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.mapAddToSelf(1.0E-12);
      int int0 = openMapRealVector2.getMaxIndex();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector5.ebeMultiply_original(openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9914_dup1()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 38;
      doubleArray0[1] = (double) 38;
      doubleArray0[2] = (double) 38;
      doubleArray0[3] = (double) 38;
      doubleArray0[4] = (double) 38;
      doubleArray0[5] = (double) 38;
      doubleArray0[6] = (double) 38;
      doubleArray0[7] = (double) 38;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 38.0);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) arrayRealVector0);
      openMapRealVector1.set(38.0);
      double double0 = openMapRealVector0.getL1Distance(openMapRealVector1);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.copy();
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.copy();
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.append(doubleArray0);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(openMapRealVector4, 0);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(doubleArray0);
      boolean boolean0 = openMapRealVector6.isDefaultValue(1625.159643252387);
      openMapRealVector0.unitize();
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector((-1), 0);
      OpenMapRealVector openMapRealVector8 = new OpenMapRealVector(openMapRealVector1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (8)
      openMapRealVector5.getL1Distance(openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3871()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (double) 0;
      doubleArray0[1] = (double) 0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      openMapRealVector1.set(576.191372612);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      openMapRealVector1.setSubVector(0, (RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector2);
      openMapRealVector1.set(0);
      double[] doubleArray1 = new double[4];
      doubleArray1[0] = 576.191372612;
      doubleArray1[1] = (double) 0;
      doubleArray1[2] = 6.283185307179586;
      doubleArray1[3] = 0.0;
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2 != 4
      openMapRealVector0.getL1Distance(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2877()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      openMapRealVector0.set(0.0);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      int int0 = 696;
      openMapRealVector2.setSubVector(0, (RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = null;
      openMapRealVector3 = new OpenMapRealVector((OpenMapRealVector) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test742()  throws Throwable  {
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
      doubleArray1[3] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      openMapRealVector1.set((-1682.63058589));
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      // Undeclared exception: java.lang.UnsupportedOperationException
      // Not supported
      openMapRealVector_OpenMapSparseIterator0.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12719()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 1553.1);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapSubtract(1553.1);
      Iterator<RealVector.Entry> iterator0 = openMapRealVector0.iterator();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      double double0 = openMapRealVector0.dotProduct(openMapRealVector2);
      Floor floor0 = new Floor();
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply_original(openMapRealVector0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.mapAdd(1.0E-12);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.copy();
      OpenMapRealVector openMapRealVector6 = (OpenMapRealVector)openMapRealVector0.projection((RealVector) openMapRealVector2);
      Double double1 = new Double(1.0E-12);
      int int0 = openMapRealVector4.hashCode();
      Double double2 = new Double(1.0E-12);
      OpenMapRealVector openMapRealVector7 = openMapRealVector1.unitVector();
      OpenMapRealVector openMapRealVector8 = new OpenMapRealVector(openMapRealVector1);
      OpenMapRealVector openMapRealVector9 = (OpenMapRealVector)openMapRealVector5.mapSubtractToSelf((-1293.4655870207018));
      double double3 = openMapRealVector2.getSparsity();
      OpenMapRealVector openMapRealVector10 = openMapRealVector1.projection(doubleArray0);
      OpenMapRealMatrix openMapRealMatrix0 = (OpenMapRealMatrix)openMapRealVector2.outerProduct((RealVector) openMapRealVector9);
      OpenMapRealVector openMapRealVector11 = openMapRealVector0.append((RealVector) openMapRealVector4);
      double double4 = openMapRealVector2.getLInfDistance(doubleArray0);
      OpenMapRealVector openMapRealVector12 = openMapRealVector7.mapAdd(1.0E-12);
      OpenMapRealVector openMapRealVector13 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector10);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 2
      openMapRealVector7.dotProduct((RealVector) openMapRealVector11);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12713()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 1553.1);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapSubtract(1553.1);
      Iterator<RealVector.Entry> iterator0 = openMapRealVector0.iterator();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      double double0 = openMapRealVector0.dotProduct(openMapRealVector2);
      Floor floor0 = new Floor();
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply_original(openMapRealVector0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.mapAdd(1.0E-12);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.copy();
      OpenMapRealVector openMapRealVector6 = (OpenMapRealVector)openMapRealVector0.projection((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector7 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector5);
      int int0 = 32;
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 32
      openMapRealVector4.checkVectorDimensions(32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8257()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(62, 62);
      boolean boolean0 = openMapRealVector0.isNaN();
      double[] doubleArray0 = openMapRealVector0.getData();
      RealVector realVector0 = openMapRealVector0.mapSubtractToSelf(0);
      Double double0 = new Double(0.19999954120254515);
      Double double1 = new Double(1.0E-12);
      int int0 = openMapRealVector0.getMaxIndex();
      openMapRealVector0.set(62);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append(doubleArray0);
      double double2 = openMapRealVector1.getL1Norm();
      Double double3 = new Double((-2464.9485461));
      openMapRealVector1.setSubVector(61, realVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply_original(realVector0);
      double[] doubleArray1 = new double[7];
      doubleArray1[0] = (-2464.9485461);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.mapAdd(1.0E-12);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray1, 0.19999954120254515);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.ebeMultiply(realVector0);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(openMapRealVector5);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 124 != 62
      openMapRealVector1.subtract((RealVector) openMapRealVector6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5253()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 1553.1);
      RealVector realVector0 = openMapRealVector0.mapSubtract(1553.1);
      Iterator<RealVector.Entry> iterator0 = openMapRealVector0.iterator();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      double double0 = openMapRealVector0.dotProduct(openMapRealVector1);
      Floor floor0 = new Floor();
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply_original(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.mapAdd(1.0E-12);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0);
      RealVector realVector1 = openMapRealVector3.combine(1.0E-12, 2296.65135356247, (RealVector) arrayRealVector0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.copy();
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray0, 1.0E-12);
      OpenMapRealVector openMapRealVector6 = openMapRealVector4.ebeMultiply((RealVector) openMapRealVector0);
      Double double1 = new Double(3914.960031639707);
      Double double2 = new Double(1.0E-12);
      Double[] doubleArray1 = new Double[1];
      doubleArray1[0] = double2;
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(doubleArray1);
      openMapRealVector3.unitize();
      int int0 = openMapRealVector6.hashCode();
      int int1 = 51;
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (51)
      openMapRealVector7.setSubVector(51, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3688()  throws Throwable  {
    try {
      int int0 = 62;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(62, 62);
      boolean boolean0 = openMapRealVector0.isNaN();
      double[] doubleArray0 = openMapRealVector0.getData();
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.projection(doubleArray0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.subtract(openMapRealVector1);
      openMapRealVector0.setSubVector(0, doubleArray0);
      int int1 = 1165;
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(0, 1165);
      double double0 = openMapRealVector1.dotProduct(openMapRealVector0);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      double double1 = openMapRealVector3.getL1Distance(openMapRealVector4);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      boolean boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray0);
      boolean boolean2 = openMapRealVector5.isInfinite();
      double double2 = openMapRealVector0.getEntry(0);
      double double3 = openMapRealVector4.getLInfDistance((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector4.ebeMultiply((RealVector) openMapRealVector1);
      // Undeclared exception: org.apache.commons.math.exception.MathArithmeticException
      // zero norm
      openMapRealVector5.unitVector();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1689()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[1];
      Double double0 = new Double(0.0);
      doubleArray0[0] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      Double double1 = new Double(1.0E-12);
      Double double2 = new Double(1862.9603428620887);
      Double double3 = new Double((double) doubleArray0[0]);
      Double double4 = new Double(36.99506);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAdd(0.0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      boolean boolean0 = openMapRealVector1.isNaN();
      int int0 = 17;
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(17, 1.986821492305628E-8);
      double[] doubleArray1 = new double[2];
      doubleArray1[0] = 1.0E-12;
      doubleArray1[1] = 1.986821492305628E-8;
      RealMatrix realMatrix0 = openMapRealVector2.outerProduct(doubleArray1);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 17
      openMapRealVector1.getL1Distance((RealVector) openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test531()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(62, 62);
      boolean boolean0 = openMapRealVector0.isNaN();
      double[] doubleArray0 = openMapRealVector0.getData();
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.projection(doubleArray0);
      openMapRealVector0.setSubVector(0, doubleArray0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(0, 1165);
      double double0 = openMapRealVector1.dotProduct(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      double double1 = openMapRealVector2.getL1Distance(openMapRealVector3);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      boolean boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      boolean boolean2 = openMapRealVector4.isInfinite();
      double double2 = openMapRealVector0.getEntry(0);
      OpenMapRealVector openMapRealVector5 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector1);
      // Undeclared exception: org.apache.commons.math.exception.MathArithmeticException
      // zero norm
      openMapRealVector4.unitVector();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10072()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 720.8381054251839;
      Double double0 = new Double(720.8381054251839);
      Double double1 = new Double(720.8381054251839);
      Double double2 = new Double(720.8381054251839);
      Double double3 = new Double(720.8381054251839);
      Double double4 = new Double(720.8381054251839);
      Double[] doubleArray1 = new Double[5];
      doubleArray1[0] = double1;
      Double double5 = Double.valueOf(720.8381054251839);
      doubleArray1[1] = double5;
      doubleArray1[2] = double0;
      doubleArray1[3] = (Double) 720.8381054251839;
      doubleArray1[4] = double3;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      double double6 = openMapRealVector1.getL1Norm();
      double double7 = openMapRealVector1.dotProduct((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      openMapRealVector0.set(0.0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 5 != 4
      openMapRealVector1.getDistance(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4106()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[6];
      Double double0 = new Double(0.0);
      doubleArray0[0] = double0;
      Double double1 = new Double(0.0);
      doubleArray0[1] = double1;
      Double double2 = new Double(0.0);
      doubleArray0[2] = double2;
      Double double3 = new Double(1.0);
      doubleArray0[3] = double3;
      Double double4 = new Double((double) doubleArray0[3]);
      doubleArray0[4] = double4;
      Double double5 = new Double((-2556.5626));
      doubleArray0[5] = double5;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.copy();
      RealVector realVector0 = openMapRealVector3.combineToSelf(0.0, 0.0, (RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.subtract((RealVector) openMapRealVector3);
      double[] doubleArray1 = openMapRealVector2.toArray();
      double double6 = openMapRealVector4.getMinValue();
      OpenMapRealVector openMapRealVector5 = openMapRealVector4.mapAdd(1.0E-12);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(doubleArray1, (-2556.5626));
      double double7 = openMapRealVector3.dotProduct(openMapRealVector4);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector2.ebeMultiply_original(openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2389()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (-1.0);
      doubleArray0[1] = 8169132.319096361;
      doubleArray0[2] = 2094.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 1861.486459527787);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) arrayRealVector1);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.append((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.append(doubleArray0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, true);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector0.ebeDivide(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1063()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[1];
      Double double0 = new Double(74.157300959);
      doubleArray0[0] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      double double1 = openMapRealVector0.getDistance((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.append((RealVector) openMapRealVector1);
      double double2 = openMapRealVector0.getDistance((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector2);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, arrayRealVector0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2 != 4
      openMapRealVector2.dotProduct((RealVector) arrayRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8734()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(713, 104, 104);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, openMapRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, arrayRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector2);
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 104;
      doubleArray0[1] = (double) 0;
      doubleArray0[0] = (double) 104;
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(arrayRealVector2);
      RealVector realVector0 = openMapRealVector2.map(sinc0);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector0.mapMultiply(104.0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
      double double0 = openMapRealVector3.getEntry(688);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append(doubleArray0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector2.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getIndex();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8726()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(713, 104, 104);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, openMapRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, arrayRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector2);
      int int0 = openMapRealVector0.getMinIndex();
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 104;
      doubleArray0[1] = (double) 0;
      doubleArray0[2] = (double) 104;
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(arrayRealVector2);
      RealVector realVector0 = openMapRealVector2.map(sinc0);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector0.mapMultiply(104.0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
      double double0 = openMapRealVector3.getEntry(688);
      OpenIntToDoubleHashMap.Iterator openIntToDoubleHashMap_Iterator0 = null;
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append(doubleArray0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector2.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getIndex();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8584()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      double[] doubleArray1 = new double[6];
      doubleArray1[0] = 5513.807168514966;
      doubleArray1[1] = 31.9884537;
      doubleArray1[3] = (-2208.13735967);
      doubleArray1[4] = (-2208.13735967);
      doubleArray1[5] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1);
      Sinc sinc0 = new Sinc();
      RealVector realVector0 = openMapRealVector0.mapMultiply((-344.069597063681));
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.subtract((RealVector) openMapRealVector0);
      int int0 = openMapRealVector0.getDimension();
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply(realVector0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector0.ebeMultiply_original(openMapRealVector1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8158()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(713, 104, 104);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, openMapRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, arrayRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector2);
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 104;
      doubleArray0[1] = (double) 0;
      doubleArray0[2] = (double) 104;
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(arrayRealVector2);
      RealVector realVector0 = openMapRealVector2.map(sinc0);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector0.mapMultiply(104.0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
      double double0 = openMapRealVector3.getEntry(688);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append(doubleArray0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector2.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getIndex();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4569()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(713, 104, 104);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, openMapRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, arrayRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector2);
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 104;
      doubleArray0[1] = (double) 0;
      doubleArray0[2] = (double) 104;
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(arrayRealVector2);
      RealVector realVector0 = openMapRealVector2.map(sinc0);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector0.mapMultiply(104.0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
      double double0 = openMapRealVector3.getEntry(688);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append(doubleArray0);
      double double1 = openMapRealVector5.getEntry(104);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector5.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getIndex();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3361()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(713, 104, 104);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, openMapRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, arrayRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector2);
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 104;
      doubleArray0[1] = (double) 0;
      doubleArray0[0] = (double) 104;
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(arrayRealVector2);
      RealVector realVector0 = openMapRealVector2.map(sinc0);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector0.mapMultiply(104.0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
      double double0 = openMapRealVector3.getEntry(688);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append(doubleArray0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector2.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getIndex();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2993()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(713, 104, 104);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(0);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(arrayRealVector0, openMapRealVector0);
      ArrayRealVector arrayRealVector2 = new ArrayRealVector(arrayRealVector1, arrayRealVector0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append((RealVector) arrayRealVector2);
      int int0 = openMapRealVector0.getMinIndex();
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 104;
      doubleArray0[1] = (double) 0;
      doubleArray0[2] = (double) 104;
      Sinc sinc0 = new Sinc();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(arrayRealVector2);
      RealVector realVector0 = openMapRealVector2.map(sinc0);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector0.mapMultiply(104.0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector0);
      double double0 = openMapRealVector3.getEntry(688);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append(doubleArray0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector2.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getIndex();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5559()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[3];
      Double double0 = new Double((-1141.38));
      doubleArray0[0] = double0;
      Double double1 = new Double((-1141.38));
      doubleArray0[1] = double1;
      Double double2 = new Double(5.5682249974119644E-5);
      doubleArray0[2] = double2;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, (double) doubleArray0[2]);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.subtract(openMapRealVector1);
      double[] doubleArray1 = new double[3];
      doubleArray1[0] = 1.0E-12;
      doubleArray1[1] = (double) doubleArray0[0];
      doubleArray1[2] = 5.5682249974119644E-5;
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.subtract((RealVector) openMapRealVector1);
      int int0 = openMapRealVector0.getDimension();
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.subtract((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(4, 0.0);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 4 != 3
      openMapRealVector6.projection(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19878()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 2204.68;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 2204.68);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      RealVector realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector1.combine((-1820.2), 2204.68, (RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.copy();
      OpenMapRealVector openMapRealVector5 = (OpenMapRealVector)openMapRealVector3.add((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.append(doubleArray0);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(openMapRealVector2);
      OpenMapRealVector openMapRealVector8 = openMapRealVector7.subtract((RealVector) openMapRealVector1);
      double double0 = OpenMapRealVector.DEFAULT_ZERO_TOLERANCE;
      OpenMapRealVector openMapRealVector9 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector10 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector11 = openMapRealVector0.unitVector();
      OpenMapRealVector openMapRealVector12 = (OpenMapRealVector)realVector0.add((RealVector) openMapRealVector10);
      OpenMapRealVector openMapRealVector13 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector12);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (216)
      openMapRealVector5.setSubVector(216, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19505()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 0.0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector();
      boolean boolean0 = openMapRealVector2.equals(openMapRealVector3);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector5 = (OpenMapRealVector)openMapRealVector0.add((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector6 = openMapRealVector5.subtract((RealVector) openMapRealVector4);
      OpenMapRealVector openMapRealVector7 = openMapRealVector2.append(doubleArray0);
      OpenMapRealVector openMapRealVector8 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector9 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
      openMapRealVector8.unitize();
      int int0 = 2008;
      OpenMapRealVector openMapRealVector10 = new OpenMapRealVector(openMapRealVector7, 2008);
      Object object0 = new Object();
      boolean boolean1 = openMapRealVector10.equals(object0);
      boolean boolean2 = openMapRealVector2.isNaN();
      Double[] doubleArray1 = new Double[4];
      doubleArray1[0] = (Double) 0.0;
      Double double0 = new Double(1.0E-12);
      doubleArray1[1] = double0;
      doubleArray1[2] = (Double) 1.0E-12;
      doubleArray1[3] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector11 = new OpenMapRealVector(doubleArray1);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0, false);
      OpenMapRealVector openMapRealVector12 = openMapRealVector11.append((RealVector) arrayRealVector0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (2,008)
      openMapRealVector11.setEntry(2008, Double.NEGATIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22428()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      Double double0 = new Double((-1447.946138));
      Double[] doubleArray1 = new Double[6];
      doubleArray1[0] = double0;
      doubleArray1[1] = double0;
      doubleArray1[2] = doubleArray1[1];
      doubleArray1[3] = double0;
      doubleArray1[4] = doubleArray1[1];
      doubleArray1[5] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0);
      ArrayRealVector arrayRealVector1 = (ArrayRealVector)arrayRealVector0.ebeMultiply((RealVector) openMapRealVector0);
      ArrayRealVector arrayRealVector2 = arrayRealVector0.combine((-1.0), 1.0E-12, arrayRealVector1);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector0.ebeMultiply_original(arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22843()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      Double double0 = new Double(1.0E-6);
      Double[] doubleArray1 = new Double[6];
      doubleArray1[0] = double0;
      doubleArray1[1] = double0;
      doubleArray1[2] = doubleArray1[1];
      doubleArray1[3] = double0;
      doubleArray1[4] = doubleArray1[0];
      doubleArray1[5] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1);
      double[] doubleArray2 = openMapRealVector0.getData();
      Iterator<RealVector.Entry> iterator0 = openMapRealVector0.sparseIterator();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0);
      ArrayRealVector arrayRealVector1 = (ArrayRealVector)arrayRealVector0.ebeMultiply((RealVector) openMapRealVector0);
      Iterator<RealVector.Entry> iterator1 = arrayRealVector1.iterator();
      ArrayRealVector arrayRealVector2 = arrayRealVector1.projection(arrayRealVector0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector0.ebeMultiply_original(arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17878()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 2204.68;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 2204.68);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      RealVector realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector1.combine((-1820.2), 2204.68, (RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.copy();
      OpenMapRealVector openMapRealVector5 = (OpenMapRealVector)openMapRealVector3.add((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.append(doubleArray0);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(openMapRealVector2);
      OpenMapRealVector openMapRealVector8 = openMapRealVector7.subtract((RealVector) openMapRealVector1);
      double double0 = OpenMapRealVector.DEFAULT_ZERO_TOLERANCE;
      OpenMapRealVector openMapRealVector9 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector10 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector11 = (OpenMapRealVector)realVector0.add((RealVector) openMapRealVector10);
      OpenMapRealVector openMapRealVector12 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector11);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (216)
      openMapRealVector5.setSubVector(216, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2352()  throws Throwable  {
    try {
      Double double0 = new Double(220);
      Double double1 = new Double(2814.122884);
      Double double2 = new Double((-18));
      Double double3 = new Double(414.37092371);
      Double double4 = new Double(3294198.0);
      Double double5 = new Double(2814.122884);
      Double[] doubleArray0 = new Double[9];
      doubleArray0[0] = double2;
      doubleArray0[1] = double2;
      doubleArray0[2] = double3;
      doubleArray0[3] = double3;
      Double double6 = new Double(2814.122884);
      doubleArray0[4] = double6;
      Double double7 = new Double(414.37092371);
      doubleArray0[5] = double7;
      doubleArray0[6] = double1;
      doubleArray0[7] = double3;
      doubleArray0[8] = double5;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.mapAdd((-792.555085));
      boolean boolean0 = openMapRealVector0.isDefaultValue(414.37092371);
      double[] doubleArray1 = new double[8];
      doubleArray1[0] = (-792.555085);
      doubleArray1[1] = 1.0E-12;
      doubleArray1[2] = (-792.555085);
      doubleArray1[3] = (double) doubleArray0[5];
      doubleArray1[4] = (double) doubleArray0[2];
      doubleArray1[5] = (-792.555085);
      doubleArray1[6] = (double) (-18);
      doubleArray1[7] = 2814.122884;
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 9 != 8
      openMapRealVector2.getDistance(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1914()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 2204.68;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 2204.68);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      RealVector realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0);
      boolean boolean0 = openMapRealVector0.equals(openMapRealVector1);
      double double0 = openMapRealVector0.getDistance(doubleArray0);
      RealVector realVector1 = openMapRealVector0.mapSubtract(1.1730463525082348E-7);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.mapAddToSelf(1936.17);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.mapAddToSelf(1.0);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector2.new OpenMapSparseIterator();
      // Undeclared exception: java.lang.UnsupportedOperationException
      // Not supported
      openMapRealVector_OpenMapSparseIterator0.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1579()  throws Throwable  {
    try {
      int int0 = (-16);
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (double) (-16);
      doubleArray0[1] = (double) (-16);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf((-308.615));
      RealVector realVector0 = null;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0, (-16.0));
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector1);
      Double[] doubleArray1 = new Double[6];
      doubleArray1[0] = (Double) 1.0E-12;
      doubleArray1[1] = (Double) (-16.0);
      Double double0 = new Double(1.0E-12);
      doubleArray1[2] = double0;
      doubleArray1[3] = (Double) (-16.0);
      doubleArray1[4] = (Double) 1.0E-12;
      Double double1 = new Double(1.0E-12);
      doubleArray1[5] = double1;
      ArrayRealVector arrayRealVector0 = null;
      arrayRealVector0 = new ArrayRealVector(doubleArray1, 185, (-16));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1212()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(718.53547162);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(5, 5, 1.0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector3);
      Double[] doubleArray1 = new Double[1];
      Double double0 = new Double(1.0E-12);
      doubleArray1[0] = double0;
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(openMapRealVector2, 0);
      double double1 = openMapRealVector2.getDistance(doubleArray0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector0.subtract(doubleArray0);
      double double2 = openMapRealVector2.getDistance((RealVector) openMapRealVector6);
      double double3 = openMapRealVector1.getL1Distance((RealVector) openMapRealVector4);
      RealMatrix realMatrix0 = openMapRealVector2.outerProduct(doubleArray0);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector6.new OpenMapSparseIterator();
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getIndex();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1090()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      double double0 = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(2085.45);
      RealVector realVector0 = null;
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      int int0 = 180;
      Double[] doubleArray1 = new Double[1];
      doubleArray1[0] = (Double) 1.0E-12;
      ArrayRealVector arrayRealVector0 = null;
      arrayRealVector0 = new ArrayRealVector(doubleArray1, (-939), 25);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test719()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(718.53547162);
      int int0 = 5;
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(5, 5, 1.0);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector3);
      Double[] doubleArray1 = new Double[1];
      Double double0 = new Double(1.0E-12);
      doubleArray1[0] = double0;
      int int1 = 0;
      ArrayRealVector arrayRealVector0 = null;
      arrayRealVector0 = new ArrayRealVector(doubleArray1, 5, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6106()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = 247.047859;
      doubleArray0[1] = 247.047859;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 247.047859);
      Acos acos0 = new Acos();
      double double0 = acos0.value(247.047859);
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.map(acos0);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapSubtract(247.047859);
      double double1 = openMapRealVector1.dotProduct((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.append(openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = (OpenMapRealVector)openMapRealVector1.mapSubtractToSelf(0.0);
      double[] doubleArray1 = openMapRealVector0.toArray();
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector4);
      double double2 = openMapRealVector5.getDistance((RealVector) openMapRealVector2);
      boolean boolean0 = openMapRealVector5.isInfinite();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector7 = (OpenMapRealVector)openMapRealVector6.combineToSelf(Double.NaN, 285.4767501828252, (RealVector) openMapRealVector1);
      Double[] doubleArray2 = new Double[2];
      doubleArray2[0] = (Double) 1.0E-12;
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector4.new OpenMapSparseIterator();
      boolean boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      OpenMapRealVector openMapRealVector8 = openMapRealVector5.append(doubleArray1);
      Double double3 = new Double(1560.0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector0.ebeDivide(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3256()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = 247.047859;
      doubleArray0[1] = 2841.21988;
      doubleArray0[2] = 2841.21988;
      doubleArray0[3] = 584.816204569;
      doubleArray0[4] = (-1468.8805194526974);
      doubleArray0[5] = (-395.176374387375);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 1875.05171688299);
      Acos acos0 = new Acos();
      double double0 = acos0.value(247.047859);
      RealVector realVector0 = openMapRealVector0.map(acos0);
      RealMatrix realMatrix0 = openMapRealVector0.outerProduct(doubleArray0);
      int int0 = openMapRealVector0.getMinIndex();
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector0.new OpenMapSparseIterator();
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply(realVector0);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0, doubleArray0);
      double double1 = openMapRealVector0.getDistance((RealVector) openMapRealVector1);
      double double2 = openMapRealVector0.getLInfDistance(realVector0);
      boolean boolean1 = realVector0.isInfinite();
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.copy();
      double double3 = openMapRealVector0.dotProduct((RealVector) openMapRealVector1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (16)
      openMapRealVector2.setSubVector(5, (RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2912()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (-1294.016266386546);
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = 0.6;
      doubleArray0[4] = 1007.33759;
      doubleArray0[5] = (-898.6172148219);
      doubleArray0[6] = 1.501450012019846;
      doubleArray0[7] = (-2133.0);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 1.501450012019846);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply(doubleArray0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply(doubleArray0);
      RealVector realVector0 = openMapRealVector2.mapMultiplyToSelf((-1.0));
      RealVector realVector1 = openMapRealVector0.add((RealVector) openMapRealVector2);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.setValue(1007.33759);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1228()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[1];
      Double double0 = new Double((-1090.37275994));
      doubleArray0[0] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.copy();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector((RealVector) openMapRealVector0);
      double double1 = openMapRealVector0.getL1Distance(openMapRealVector1);
      double[] doubleArray1 = openMapRealVector2.getData();
      double double2 = openMapRealVector2.getDistance((RealVector) openMapRealVector0);
      double double3 = openMapRealVector2.cosine(doubleArray1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.mapAdd(1126.524762);
      double double4 = openMapRealVector3.dotProduct((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply_original(openMapRealVector3);
      double double5 = openMapRealVector4.getNorm();
      double[] doubleArray2 = openMapRealVector4.toArray();
      double double6 = openMapRealVector3.getL1Distance(doubleArray1);
      RealVector realVector0 = openMapRealVector1.add((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.subtract(doubleArray1);
      RealVector realVector1 = openMapRealVector4.mapSubtract(1.0);
      double double7 = openMapRealVector0.dotProduct((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector6 = openMapRealVector1.append(openMapRealVector5);
      RealVector realVector2 = openMapRealVector6.mapSubtractToSelf(1.0);
      double[] doubleArray3 = openMapRealVector3.toArray();
      OpenMapRealVector openMapRealVector7 = openMapRealVector0.ebeMultiply(realVector0);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray1, doubleArray1);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 2
      realVector0.getDistance((RealVector) arrayRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1174()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (-1294.016266386546);
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = 0.625;
      doubleArray0[4] = 1007.33759;
      doubleArray0[5] = (-898.6172148219);
      doubleArray0[6] = 0.0;
      doubleArray0[7] = (-2133.0);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 0.0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply(doubleArray0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply(doubleArray0);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector2.mapMultiplyToSelf((-1.0));
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.subtract((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector5 = (OpenMapRealVector)openMapRealVector0.add((RealVector) openMapRealVector2);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      double double0 = openMapRealVector5.getL1Distance(doubleArray0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.setValue(1007.33759);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1024()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      double double0 = openMapRealVector0.dotProduct(openMapRealVector1);
      double double1 = openMapRealVector1.getL1Distance(openMapRealVector0);
      RealVector realVector0 = openMapRealVector0.mapSubtract(0.1428571343421936);
      double double2 = openMapRealVector1.dotProduct(realVector0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector();
      RealVector realVector1 = openMapRealVector1.mapSubtractToSelf((-3210.60286098));
      double[] doubleArray1 = openMapRealVector1.toArray();
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 6 != 0
      openMapRealVector3.getDistance((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3765()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, (-1883.25289));
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      double double0 = openMapRealVector1.getNorm();
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.mapAdd(0.0);
      RealVector realVector0 = openMapRealVector0.mapDivideToSelf(1218.077747364);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.mapAddToSelf(1600.0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.mapAddToSelf(0.14285714285714285);
      Double[] doubleArray1 = new Double[6];
      doubleArray1[0] = (Double) 1.0E-12;
      doubleArray1[1] = (Double) 1.0E-12;
      doubleArray1[2] = (Double) 1.0E-12;
      Double double1 = new Double(1.0E-12);
      doubleArray1[3] = double1;
      doubleArray1[4] = (Double) 1.0E-12;
      doubleArray1[5] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray1, (double) doubleArray1[2]);
      double double2 = openMapRealVector5.getLInfNorm();
      double double3 = openMapRealVector5.getLInfNorm();
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(openMapRealVector3);
      OpenMapRealVector openMapRealVector7 = openMapRealVector0.ebeMultiply_original(openMapRealVector4);
      OpenMapRealVector openMapRealVector8 = new OpenMapRealVector((-992));
      OpenMapRealVector openMapRealVector9 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (-992)
      openMapRealVector8.append((double) doubleArray1[4]);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19153()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[1];
      Double double0 = new Double(23.049349020695757);
      doubleArray0[0] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 23.049349020695757);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      double[] doubleArray1 = new double[1];
      double double1 = openMapRealVector1.getDistance(doubleArray1);
      RealVector realVector0 = openMapRealVector0.mapSubtract(23.049349020695757);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.append(doubleArray1);
      int int0 = openMapRealVector3.getMinIndex();
      double double2 = openMapRealVector0.getL1Norm();
      boolean boolean0 = openMapRealVector3.isInfinite();
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.append((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.append(realVector0);
      int int1 = 2339;
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(2339, 2339);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector((RealVector) openMapRealVector6);
      double double3 = openMapRealVector0.getL1Distance(doubleArray1);
      OpenMapRealVector openMapRealVector8 = openMapRealVector5.ebeMultiply((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector9 = new OpenMapRealVector(2339, 234);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2,339 != 1
      openMapRealVector9.getLInfDistance(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19150()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[1];
      Double double0 = new Double(23.049349020695757);
      doubleArray0[0] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 23.049349020695757);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      double[] doubleArray1 = new double[1];
      double double1 = openMapRealVector1.getDistance(doubleArray1);
      RealVector realVector0 = openMapRealVector0.mapSubtract(23.049349020695757);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.append(doubleArray1);
      int int0 = openMapRealVector3.getMinIndex();
      double double2 = openMapRealVector0.getL1Norm();
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.append((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.append(realVector0);
      int int1 = 2339;
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector((RealVector) openMapRealVector4);
      double double3 = openMapRealVector0.getL1Distance(doubleArray1);
      OpenMapRealVector openMapRealVector7 = openMapRealVector5.ebeMultiply((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector8 = new OpenMapRealVector(2339, 234);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2,339 != 1
      openMapRealVector8.getLInfDistance(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19053()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[1];
      Double double0 = new Double(23.049349020695757);
      doubleArray0[0] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 23.049349020695757);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      double[] doubleArray1 = new double[1];
      double double1 = openMapRealVector1.getDistance(doubleArray1);
      OpenMapRealVector openMapRealVector2 = (OpenMapRealVector)openMapRealVector0.mapSubtract(23.049349020695757);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(doubleArray0);
      int int0 = openMapRealVector2.hashCode();
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.append(doubleArray1);
      int int1 = openMapRealVector4.getMinIndex();
      double double2 = openMapRealVector0.getL1Norm();
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector6 = openMapRealVector1.append((RealVector) openMapRealVector2);
      int int2 = 2339;
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector((RealVector) openMapRealVector5);
      double double3 = openMapRealVector0.getL1Distance(doubleArray1);
      OpenMapRealVector openMapRealVector8 = openMapRealVector6.ebeMultiply((RealVector) openMapRealVector4);
      OpenMapRealVector openMapRealVector9 = new OpenMapRealVector(2339, 234);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2,339 != 1
      openMapRealVector9.getLInfDistance(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18891()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[1];
      Double double0 = new Double(23.049349020695757);
      doubleArray0[0] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 23.049349020695757);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      double[] doubleArray1 = new double[1];
      double double1 = openMapRealVector1.getDistance(doubleArray1);
      RealVector realVector0 = openMapRealVector0.mapSubtract(23.049349020695757);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.append(doubleArray1);
      int int0 = openMapRealVector3.getMinIndex();
      double double2 = openMapRealVector0.getL1Norm();
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.append((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.append(realVector0);
      int int1 = 2339;
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(2339, 2339);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector((RealVector) openMapRealVector6);
      double double3 = openMapRealVector0.getL1Distance(doubleArray1);
      OpenMapRealVector openMapRealVector8 = openMapRealVector5.ebeMultiply((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector9 = new OpenMapRealVector(2339, 234);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2,339 != 1
      openMapRealVector9.getLInfDistance(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18279()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[1];
      Double double0 = new Double(22.334276615587896);
      doubleArray0[0] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 22.334276615587896);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.unitVector();
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.mapAdd((-2786.0));
      double[] doubleArray1 = new double[1];
      double double1 = openMapRealVector1.getDistance(doubleArray1);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector0.mapSubtract(22.334276615587896);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      ArrayRealVector arrayRealVector0 = (ArrayRealVector)openMapRealVector3.add(doubleArray1);
      openMapRealVector4.set(2964);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.append(doubleArray1);
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.append((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(openMapRealVector2);
      openMapRealVector0.set(1.0E-12);
      double double2 = openMapRealVector7.getL1Distance(openMapRealVector6);
      double double3 = openMapRealVector7.getNorm();
      openMapRealVector6.set((-1.0));
      OpenMapRealVector openMapRealVector8 = new OpenMapRealVector((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector9 = openMapRealVector3.ebeMultiply_original(openMapRealVector2);
      OpenMapRealVector openMapRealVector10 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector4);
      double double4 = OpenMapRealVector.DEFAULT_ZERO_TOLERANCE;
      double double5 = openMapRealVector4.getSparsity();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2 != 1
      openMapRealVector6.add(openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18647()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector0);
      int int0 = (-495);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector((-495), (-495), 1.0E-12);
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[3] = 1.0E-12;
      doubleArray0[1] = 1.0E-12;
      boolean boolean0 = openMapRealVector2.equals(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.append(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.subtract(doubleArray0);
      RealVector realVector0 = openMapRealVector4.mapSubtractToSelf(1.0E-12);
      boolean boolean1 = openMapRealVector1.isNaN();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector4.ebeMultiply_original(openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18059()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector0);
      int int0 = (-506);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector((-506), (-506), 1.0E-12);
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = 1.0E-12;
      doubleArray0[3] = 1.0E-12;
      doubleArray0[1] = 1.0E-12;
      boolean boolean0 = openMapRealVector2.equals(openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.append(doubleArray0);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.subtract(doubleArray0);
      RealVector realVector0 = openMapRealVector4.mapSubtractToSelf(1.0E-12);
      boolean boolean1 = openMapRealVector1.isNaN();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$6
      // map has been modified while iterating
      openMapRealVector4.ebeMultiply_original(openMapRealVector3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10448()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[5];
      Double double0 = new Double((-5355.844857));
      doubleArray0[0] = double0;
      Double double1 = new Double(0.0);
      doubleArray0[1] = double1;
      Double double2 = new Double(0.0);
      doubleArray0[2] = double2;
      double[] doubleArray1 = new double[9];
      doubleArray1[0] = (-1840.75);
      doubleArray1[1] = 1747.8518;
      doubleArray1[2] = (double) doubleArray0[1];
      doubleArray1[3] = (double) doubleArray0[0];
      doubleArray1[4] = 0.0;
      doubleArray1[5] = (double) doubleArray0[2];
      doubleArray1[6] = 0.0;
      doubleArray1[7] = (double) doubleArray0[0];
      doubleArray1[8] = (-5355.844857);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray1, (-5355.844857));
      RealVector realVector0 = openMapRealVector0.mapMultiplyToSelf(0.0);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.append(realVector0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector4 = null;
      openMapRealVector4 = new OpenMapRealVector(doubleArray0, (-433.3127467212601));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9656()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector0);
      Double double0 = new Double(3363.701);
      Double double1 = new Double(1.0E-12);
      Double double2 = new Double(3363.701);
      Double[] doubleArray0 = new Double[3];
      doubleArray0[0] = (Double) 1.0E-12;
      doubleArray0[1] = double0;
      doubleArray0[2] = (Double) 1.0E-12;
      Double double3 = new Double((-1448.22983460677));
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(doubleArray0, 2243.143201192584);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.mapAdd((-1671.985866799));
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.append((-1626.8007035971));
      double[] doubleArray1 = new double[8];
      doubleArray1[0] = (-1448.22983460677);
      doubleArray1[5] = (double) doubleArray0[0];
      doubleArray1[2] = 1.0E-12;
      doubleArray1[3] = 3363.701;
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(2146549039, (-53));
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(0, (-53));
      boolean boolean0 = openMapRealVector6.isNaN();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 0 != 4
      openMapRealVector6.dotProduct(openMapRealVector4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7343()  throws Throwable  {
    try {
      Double[] doubleArray0 = new Double[1];
      Double double0 = new Double((-993.9097));
      doubleArray0[0] = double0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 2924.848562516657);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      double[] doubleArray1 = openMapRealVector1.toArray();
      double double1 = openMapRealVector0.getDistance(openMapRealVector1);
      int int0 = openMapRealVector1.hashCode();
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector1.new OpenMapSparseIterator();
      RealVector.Entry realVector_Entry0 = openMapRealVector_OpenMapSparseIterator0.next();
      boolean boolean0 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      boolean boolean1 = openMapRealVector_OpenMapSparseIterator0.hasNext();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (2,146,315,512)
      openMapRealVector1.getSubVector(2146315512, 2146315512);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test92()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector();
      int int0 = 0;
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0, 0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 1.0E-12;
      int int1 = openMapRealVector0.getMaxIndex();
      doubleArray0[1] = 1.0E-12;
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 0 != 2
      openMapRealVector1.getDistance(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13831()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(1);
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = (double) 1;
      doubleArray0[1] = 1.0E-12;
      Abs abs0 = new Abs();
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapToSelf(abs0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
      double double0 = openMapRealVector1.getLInfNorm();
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0, 1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append((RealVector) openMapRealVector4);
      double double1 = openMapRealVector0.getL1Distance(openMapRealVector1);
      Double[] doubleArray1 = new Double[3];
      doubleArray1[0] = (Double) 1.0E-12;
      doubleArray1[1] = (Double) 1.0E-12;
      doubleArray1[2] = (Double) 1.0E-12;
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray1);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(openMapRealVector1, arrayRealVector0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector4.append((RealVector) arrayRealVector1);
      double[] doubleArray2 = openMapRealVector6.getData();
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(doubleArray2, 1.0E-12);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 8
      openMapRealVector0.add(openMapRealVector7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13371()  throws Throwable  {
    try {
      int int0 = 1;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(1);
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = (double) 1;
      doubleArray0[1] = 1.0E-12;
      Abs abs0 = new Abs();
      OpenMapRealVector openMapRealVector1 = (OpenMapRealVector)openMapRealVector0.mapToSelf(abs0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
      double double0 = openMapRealVector1.getLInfNorm();
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0, 1);
      OpenMapRealVector openMapRealVector5 = openMapRealVector0.append((RealVector) openMapRealVector4);
      double double1 = openMapRealVector0.getL1Distance(openMapRealVector1);
      Double[] doubleArray1 = new Double[3];
      doubleArray1[0] = (Double) 1.0E-12;
      doubleArray1[1] = (Double) 1.0E-12;
      doubleArray1[2] = (Double) 1.0E-12;
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray1);
      ArrayRealVector arrayRealVector1 = new ArrayRealVector(openMapRealVector1, arrayRealVector0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector4.append((RealVector) arrayRealVector1);
      double[] doubleArray2 = openMapRealVector6.getData();
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(doubleArray2, 1.0E-12);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 8
      openMapRealVector0.add(openMapRealVector7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13162()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(536, 536);
      RealVector realVector0 = openMapRealVector0.mapSubtractToSelf(536);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeMultiply(realVector0);
      openMapRealVector0.set(2.3685836608909303E-13);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(536, 68);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector(openMapRealVector2, 68);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      openMapRealVector2.getL1Distance(openMapRealVector0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18272()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(15, 15, 1156.89254067);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(15);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.append(1156.89254067);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector0);
      Double double0 = new Double(1.0E-12);
      Double[] doubleArray0 = new Double[7];
      doubleArray0[0] = (Double) 1.0E-12;
      doubleArray0[1] = (Double) 1.0E-12;
      doubleArray0[2] = (Double) 1.0E-12;
      doubleArray0[3] = (Double) 1.0E-12;
      doubleArray0[4] = (Double) 1.0E-12;
      doubleArray0[5] = (Double) 1.0E-12;
      doubleArray0[6] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      double[] doubleArray1 = new double[2];
      doubleArray1[0] = (double) doubleArray0[6];
      doubleArray1[1] = (double) doubleArray0[4];
      OpenMapRealVector openMapRealVector5 = openMapRealVector3.append(doubleArray1);
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.append(0.0);
      openMapRealVector2.set(1.0E-12);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 17 != 16
      openMapRealVector5.dotProduct((RealVector) openMapRealVector6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13730()  throws Throwable  {
    try {
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(15, 15, 15);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(15);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.append((double) 15);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(15);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector0);
      Double double0 = new Double((-3861.9048447));
      Double[] doubleArray0 = new Double[7];
      doubleArray0[0] = (Double) 1.0E-12;
      doubleArray0[1] = (Double) 1.0E-12;
      doubleArray0[2] = (Double) 1.0E-12;
      doubleArray0[3] = (Double) 1.0E-12;
      doubleArray0[4] = (Double) 1.0E-12;
      doubleArray0[5] = (Double) 1.0E-12;
      doubleArray0[6] = (Double) 1.0E-12;
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector();
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) doubleArray0[4];
      OpenMapRealVector openMapRealVector6 = openMapRealVector5.append((RealVector) arrayRealVector0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (1,797)
      openMapRealVector4.getSubVector(2, 1796);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10680()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 1.0;
      doubleArray0[1] = 1387.23667;
      double double0 = (-1669.377);
      doubleArray0[2] = (-1669.377);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      int int0 = openMapRealVector0.hashCode();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.add(openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector2);
      RealVector realVector0 = openMapRealVector2.mapSubtractToSelf(1387.23667);
      Double[] doubleArray1 = new Double[4];
      doubleArray1[0] = (Double) 1.0E-12;
      doubleArray1[1] = (Double) 1.0E-12;
      doubleArray1[2] = (Double) 1.0E-12;
      doubleArray1[3] = (Double) 1.0E-12;
      ArrayRealVector arrayRealVector0 = null;
      arrayRealVector0 = new ArrayRealVector(doubleArray1, (-345), (-345));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8616()  throws Throwable  {
    try {
      double double0 = 1156.89254067;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(15, 15, 1156.89254067);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.mapAddToSelf(15);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.append(1156.89254067);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(15);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector0);
      double[] doubleArray0 = new double[7];
      doubleArray0[6] = 1.0E-12;
      doubleArray0[1] = 1156.89254067;
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.subtract(openMapRealVector3);
      int int0 = openMapRealVector4.hashCode();
      OpenMapRealVector openMapRealVector5 = openMapRealVector2.mapAdd((-1736.92819));
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(openMapRealVector4, 15);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 15 != 30
      openMapRealVector0.subtract((RealVector) openMapRealVector6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3171()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 1.0;
      doubleArray0[1] = 1387.23667;
      doubleArray0[2] = 12.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      int int0 = openMapRealVector0.hashCode();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.add(openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(2201, 261.7006);
      int int1 = openMapRealVector5.hashCode();
      double[] doubleArray1 = new double[8];
      doubleArray1[0] = (double) 44;
      doubleArray1[1] = 1387.23667;
      doubleArray1[2] = 1.0E-12;
      doubleArray1[3] = 1387.23667;
      doubleArray1[4] = (-861.861119061917);
      doubleArray1[5] = 0.2857142686843872;
      doubleArray1[6] = 261.7006;
      doubleArray1[7] = 1.0;
      OpenMapRealVector openMapRealVector6 = openMapRealVector0.append(doubleArray1);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(1535);
      OpenMapRealVector openMapRealVector8 = openMapRealVector1.append(doubleArray1);
      OpenMapRealVector openMapRealVector9 = new OpenMapRealVector(44, 4588.727940636);
      OpenMapRealVector openMapRealVector10 = openMapRealVector9.mapAdd(1082.1032983557022);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (32)
      openMapRealVector0.getSubVector(32, 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test532()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 1.0;
      doubleArray0[1] = 1387.23667;
      doubleArray0[2] = 12.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      int int0 = openMapRealVector0.hashCode();
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.add(openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(1331, 44);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(openMapRealVector3, 44);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 3 != 47
      openMapRealVector0.cosine((RealVector) openMapRealVector6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test68()  throws Throwable  {
    try {
      int int0 = 811;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(811, 811);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(811);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      int int1 = (-2956);
      int int2 = 0;
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (double) (-2956);
      doubleArray0[1] = (double) 811;
      doubleArray0[2] = (double) (-2956);
      doubleArray0[3] = 0.0;
      doubleArray0[4] = 1.0E-12;
      doubleArray0[5] = 0.0;
      doubleArray0[6] = 1.0E-12;
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 811 != 7
      openMapRealVector0.getDistance(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6654()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 4.503599627370522E15;
      doubleArray0[1] = 4.503599627370522E15;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(1195, 1195, 4.503599627370522E15);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.mapAdd(1195);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector1);
      double double0 = openMapRealVector2.getL1Distance((RealVector) openMapRealVector1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      openMapRealVector1.mapDivideToSelf(4.503599627370522E15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5737()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = 783.24016579;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 783.24016579);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeDivide(doubleArray0);
      double double0 = openMapRealVector1.getNorm();
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector1.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.append((-568.387));
      double double1 = openMapRealVector3.getL1Distance(doubleArray0);
      RealVector realVector0 = openMapRealVector3.mapMultiply((-1712.819102202));
      OpenMapRealVector openMapRealVector5 = openMapRealVector3.mapAdd(783.24016579);
      int int0 = 3706;
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(3706, 5619.695597284182);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 2 != 1
      openMapRealVector4.getL1Distance((RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5056()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 4.503599627370496E15;
      doubleArray0[1] = 4.503599627370496E15;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(1223, 1223, 4.503599627370496E15);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.mapAdd(1223);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply((RealVector) openMapRealVector1);
      double double0 = openMapRealVector2.getL1Distance((RealVector) openMapRealVector1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      openMapRealVector1.mapDivideToSelf(4.503599627370496E15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6833()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = 783.24016579;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 783.24016579);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeDivide(doubleArray0);
      double double0 = openMapRealVector1.getNorm();
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.append((-568.387));
      double double1 = new Double(1.0E-12);
      RealVector realVector0 = openMapRealVector3.mapMultiply((-1712.819102202));
      OpenMapRealVector openMapRealVector5 = openMapRealVector3.mapAdd(1.0E-12);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(3706, (-568.387));
      RealVector realVector1 = openMapRealVector4.mapDivideToSelf(0.0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (3,706)
      openMapRealVector1.setEntry(3706, 1166.811911898504);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6111()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = 783.24016579;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 783.24016579);
      OpenMapRealVector openMapRealVector1 = openMapRealVector0.ebeDivide(doubleArray0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.mapAddToSelf(1.0E-12);
      OpenMapRealVector openMapRealVector3 = (OpenMapRealVector)openMapRealVector2.projection((RealVector) openMapRealVector0);
      double double0 = openMapRealVector2.getSparsity();
      Double[] doubleArray1 = new Double[1];
      doubleArray1[0] = (Double) 1.0E-12;
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector((RealVector) openMapRealVector0);
      boolean boolean0 = openMapRealVector4.isInfinite();
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector6 = openMapRealVector3.ebeMultiply((RealVector) openMapRealVector2);
      OpenMapRealVector.OpenMapSparseIterator openMapRealVector_OpenMapSparseIterator0 = openMapRealVector4.new OpenMapSparseIterator();
      // Undeclared exception: java.lang.UnsupportedOperationException
      // Not supported
      openMapRealVector_OpenMapSparseIterator0.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2288()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 1657.021854096366;
      doubleArray0[1] = 575.51778188679;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(doubleArray0, 1657.021854096366);
      OpenMapRealVector openMapRealVector2 = new OpenMapRealVector(openMapRealVector1);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector2.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector3 = new OpenMapRealVector((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.append((-1998.5448763438508));
      double double0 = openMapRealVector4.getL1Distance(doubleArray0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry1 = openMapRealVector1.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = 970.272565579876;
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(doubleArray1);
      RealMatrix realMatrix0 = openMapRealVector6.outerProduct(doubleArray0);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector(doubleArray1);
      OpenMapRealVector openMapRealVector8 = new OpenMapRealVector(openMapRealVector7);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 2
      openMapRealVector6.dotProduct((RealVector) openMapRealVector4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2042()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 402.42189588622733;
      doubleArray0[1] = 402.42189588622733;
      doubleArray0[2] = (-765.40214);
      doubleArray0[3] = 1.1430250008909141E-8;
      doubleArray0[4] = (-2748.78274980166);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 402.42189588622733);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.append((-505.03521470219));
      double double0 = openMapRealVector0.getL1Distance(doubleArray0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (642)
      openMapRealVector3.setSubVector(642, (RealVector) openMapRealVector2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test94()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 402.42189588622733;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = (-765.40214);
      doubleArray0[3] = 1.1430250008909141E-8;
      doubleArray0[4] = (-2748.78274980166);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0, 0.0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.append((-505.03521470219));
      double double0 = openMapRealVector0.getL1Distance(doubleArray0);
      boolean boolean0 = openMapRealVector0.isDefaultValue(402.42189588622733);
      boolean boolean1 = openMapRealVector2.equals(openMapRealVector0);
      int int0 = 2556;
      boolean boolean2 = openMapRealVector2.isNaN();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (2,556)
      openMapRealVector2.getSubVector(2556, 813);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15260()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[13];
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 1382.0962169847512;
      doubleArray0[10] = (-2864.340618347);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.subtract((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector5 = new OpenMapRealVector(openMapRealVector4);
      OpenMapRealVector openMapRealVector6 = openMapRealVector2.append(openMapRealVector3);
      OpenMapRealVector openMapRealVector7 = openMapRealVector4.append(doubleArray0);
      OpenMapRealVector openMapRealVector8 = openMapRealVector5.unitVector();
      OpenMapRealVector openMapRealVector9 = openMapRealVector1.mapAddToSelf(1.0E-12);
      OpenMapRealVector openMapRealVector10 = openMapRealVector8.append((RealVector) arrayRealVector0);
      OpenMapRealVector openMapRealVector11 = openMapRealVector10.copy();
      double double0 = openMapRealVector4.getMaxValue();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (549)
      openMapRealVector9.getEntry(549);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19238()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2864.340618347);
      doubleArray0[2] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector2);
      OpenMapRealVector openMapRealVector3 = openMapRealVector0.subtract((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector5 = openMapRealVector4.subtract(doubleArray0);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(openMapRealVector2);
      OpenMapRealVector openMapRealVector7 = openMapRealVector6.append(openMapRealVector4);
      OpenMapRealVector openMapRealVector8 = openMapRealVector0.append(doubleArray0);
      OpenMapRealVector openMapRealVector9 = openMapRealVector0.unitVector();
      OpenMapRealVector openMapRealVector10 = openMapRealVector1.mapAddToSelf(2782.22);
      OpenMapRealVector openMapRealVector11 = new OpenMapRealVector(doubleArray0, 1.0E-12);
      int int0 = openMapRealVector11.getMaxIndex();
      OpenMapRealVector openMapRealVector12 = new OpenMapRealVector(openMapRealVector11);
      OpenMapRealVector openMapRealVector13 = openMapRealVector3.mapAdd(0.0);
      // Undeclared exception: org.apache.commons.math.exception.MathArithmeticException
      // zero norm
      openMapRealVector13.cosine(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6775()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 64.18847173;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      double double0 = openMapRealVector2.getL1Distance(doubleArray0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.ebeMultiply(doubleArray0);
      Tanh tanh0 = new Tanh();
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(110, 110, 0.22675884259285267);
      RealVector realVector0 = openMapRealVector0.mapToSelf(tanh0);
      OpenMapRealVector openMapRealVector5 = openMapRealVector3.ebeDivide(doubleArray0);
      RealVector realVector1 = openMapRealVector1.map(tanh0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector1.mapAdd(1.0E-12);
      RealVector realVector2 = openMapRealVector6.combineToSelf(1.0E-12, (-1.0), doubleArray0);
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(doubleArray0);
      RealVector realVector3 = openMapRealVector5.add((RealVector) arrayRealVector0);
      RealVector realVector4 = openMapRealVector1.add(doubleArray0);
      RealVector realVector5 = openMapRealVector0.combine(0.008336750013465571, 487.02932, realVector0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector0.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector_OpenMapEntry0.getIndex();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4929()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 64.18847173;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.ebeMultiply(doubleArray0);
      openMapRealVector3.unitize();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector1);
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(doubleArray0, 64.18847173);
      OpenMapRealVector openMapRealVector5 = openMapRealVector4.subtract((RealVector) openMapRealVector1);
      double double0 = openMapRealVector1.getL1Distance(doubleArray0);
      OpenMapRealVector openMapRealVector6 = openMapRealVector5.ebeMultiply(doubleArray0);
      OpenMapRealVector openMapRealVector7 = new OpenMapRealVector((RealVector) openMapRealVector3);
      OpenMapRealVector openMapRealVector8 = openMapRealVector0.ebeMultiply_original(openMapRealVector6);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      openMapRealVector6.append((RealVector) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4395()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 64.18847173;
      doubleArray0[1] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector2.add(openMapRealVector1);
      Double[] doubleArray1 = new Double[2];
      Double double0 = new Double((-1305.452356));
      doubleArray1[0] = double0;
      OpenMapRealVector openMapRealVector4 = new OpenMapRealVector(openMapRealVector1);
      RealVector realVector0 = openMapRealVector1.add((RealVector) openMapRealVector4);
      RealVector realVector1 = openMapRealVector4.add(doubleArray0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector4.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector5 = openMapRealVector3.mapAdd(0.0);
      Double double1 = new Double(333.6311369282972);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (19)
      openMapRealVector2.getEntry(19);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3441()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 64.18847173;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 1382.0962169847512;
      doubleArray0[3] = (-2864.340618347);
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      double double0 = openMapRealVector2.getL1Distance(doubleArray0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.ebeMultiply(doubleArray0);
      openMapRealVector3.unitize();
      ArrayRealVector arrayRealVector0 = new ArrayRealVector(openMapRealVector2);
      OpenMapRealVector openMapRealVector4 = openMapRealVector1.subtract((RealVector) openMapRealVector0);
      double double1 = openMapRealVector4.getL1Distance(doubleArray0);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.ebeMultiply(doubleArray0);
      OpenMapRealVector openMapRealVector6 = new OpenMapRealVector(arrayRealVector0);
      OpenMapRealVector openMapRealVector7 = openMapRealVector6.ebeMultiply_original(openMapRealVector0);
      OpenMapRealVector openMapRealVector8 = openMapRealVector4.append((RealVector) arrayRealVector0);
      OpenMapRealVector openMapRealVector9 = openMapRealVector1.copy();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (549)
      openMapRealVector5.getEntry(549);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2652()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 64.18847173;
      doubleArray0[2] = 0.0;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector0.ebeMultiply((RealVector) openMapRealVector1);
      double double0 = openMapRealVector2.getL1Distance(doubleArray0);
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.ebeMultiply(doubleArray0);
      Tanh tanh0 = new Tanh();
      OpenMapRealVector openMapRealVector4 = (OpenMapRealVector)openMapRealVector2.mapToSelf(tanh0);
      OpenMapRealVector openMapRealVector5 = openMapRealVector1.ebeDivide(doubleArray0);
      OpenMapRealVector openMapRealVector6 = (OpenMapRealVector)openMapRealVector2.add((RealVector) openMapRealVector1);
      ArrayRealVector arrayRealVector0 = (ArrayRealVector)openMapRealVector4.add(doubleArray0);
      OpenMapRealVector.OpenMapEntry openMapRealVector_OpenMapEntry0 = openMapRealVector3.new OpenMapEntry((OpenIntToDoubleHashMap.Iterator) null);
      OpenMapRealVector openMapRealVector7 = openMapRealVector4.mapAdd(1.0E-12);
      double double1 = new Double(64.18847173);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (2,147,482,711)
      openMapRealVector1.getEntry(2147482711);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2554()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 64.18847173;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 1382.0962169847512;
      OpenMapRealVector openMapRealVector0 = new OpenMapRealVector(doubleArray0);
      OpenMapRealVector openMapRealVector1 = new OpenMapRealVector(openMapRealVector0);
      OpenMapRealVector openMapRealVector2 = openMapRealVector1.ebeMultiply((RealVector) openMapRealVector0);
      Double[] doubleArray1 = new Double[2];
      Double double0 = new Double((-1305.452356));
      doubleArray1[0] = double0;
      doubleArray1[1] = (Double) 0.0;
      OpenMapRealVector openMapRealVector3 = openMapRealVector1.append(doubleArray0);
      double double1 = openMapRealVector3.getSparsity();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // index (1,514)
      openMapRealVector2.getSubVector(1514, 1514);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}