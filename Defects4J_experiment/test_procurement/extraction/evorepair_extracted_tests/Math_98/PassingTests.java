// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import org.apache.commons.math.linear.RealMatrix;
import org.apache.commons.math.linear.RealMatrixImpl;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class PassingTests {

public void test3949()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(588, 588);
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 588;
      doubleArray0[1] = (double) 588;
      doubleArray0[2] = (double) 588;
      doubleArray0[3] = (-2113.8783128014416);
      doubleArray0[4] = (double) 588;
      doubleArray0[5] = (double) 588;
      double[][] doubleArray1 = new double[2][1];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = new double[6];
      doubleArray2[0] = (-1278.7804345412742);
      doubleArray2[1] = (-1278.7804345412742);
      doubleArray2[2] = (double) 588;
      doubleArray2[3] = (-2113.8783128014416);
      doubleArray2[1] = (-2113.8783128014416);
      int int0 = realMatrixImpl1.hashCode();
      doubleArray2[5] = 1619.25399088892;
      double[] doubleArray3 = realMatrixImpl1.operate(doubleArray2);
      RealMatrix realMatrix0 = realMatrixImpl1.transpose();
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray1);
      boolean boolean0 = realMatrixImpl2.isSquare();
      double[][] doubleArray4 = realMatrixImpl0.getDataRef();
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal column argument
      realMatrixImpl2.getColumn(690);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3377()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(588, 588);
      double[] doubleArray0 = new double[19];
      doubleArray0[0] = (double) 588;
      doubleArray0[1] = (double) 588;
      doubleArray0[4] = (double) 588;
      doubleArray0[5] = (double) 588;
      double[][] doubleArray1 = new double[2][1];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      int int0 = realMatrixImpl1.hashCode();
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // matrix is singular
      realMatrixImpl0.luDecompose();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2550()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl();
      double[] doubleArray0 = new double[6];
      double[][] doubleArray1 = new double[6][9];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl2.transpose();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1335()  throws Throwable  {
    try {
      int int0 = 588;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(588, 588);
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 588;
      doubleArray0[1] = (double) 588;
      doubleArray0[2] = (double) 588;
      doubleArray0[3] = (-2113.8783128014416);
      doubleArray0[4] = (-1278.7804345412742);
      doubleArray0[5] = (double) 588;
      double[][] doubleArray1 = new double[2][1];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      realMatrixImpl0.transpose();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2873()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-2038.79);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.getRowMatrix(0);
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      intArray0[6] = 0;
      RealMatrix realMatrix1 = realMatrix0.getSubMatrix(intArray0, intArray0);
      RealMatrix realMatrix2 = realMatrixImpl0.multiply(realMatrix0);
      double[][] doubleArray1 = new double[5][4];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrixImpl0.getRow(237);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1875()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl();
      double[] doubleArray0 = new double[1];
      double double0 = 330.9;
      double double1 = 1403.2;
      double double2 = 1137.86319843;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl1.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl();
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl3.subtract((RealMatrix) realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6984()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      double[][] doubleArray1 = new double[2][5];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, false);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      String string0 = realMatrixImpl0.toString();
      int int0 = realMatrixImpl0.hashCode();
      double[][] doubleArray3 = realMatrixImpl0.getData();
      double[][] doubleArray4 = realMatrixImpl0.getDataRef();
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // coefficient matrix is not square
      realMatrixImpl0.inverse();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test833()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[3][5];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0[1]);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Matrices are not multiplication compatible.
      realMatrixImpl1.multiply(realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test108128()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      double[][] doubleArray2 = realMatrixImpl0.getDataRef();
      double[] doubleArray3 = new double[7];
      doubleArray3[0] = 2109.8223;
      doubleArray3[1] = 2818.0526705783;
      doubleArray3[2] = 1.0E-11;
      doubleArray3[3] = 8300918.595070625;
      doubleArray3[4] = 3095.5081185995;
      doubleArray3[5] = 1769.503082;
      doubleArray3[6] = 2880.27026102724;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate_original(doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2856()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 1.0E-11;
      doubleArray0[1] = (-3618.6460985758);
      doubleArray0[2] = (-3618.6460985758);
      doubleArray0[3] = 4.9E-324;
      doubleArray0[4] = 0.0;
      double[][] doubleArray1 = new double[5][8];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // matrix is singular
      realMatrixImpl0.luDecompose();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2072()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      double[][] doubleArray1 = new double[1][7];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1, false);
      double[] doubleArray3 = realMatrixImpl0.operate_original(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrixImpl0.getRowMatrix((-819));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2993()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl1.preMultiply((RealMatrix) realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1540()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[13];
      double[][] doubleArray1 = new double[3][2];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarAdd(10.0);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrixImpl0.getRowMatrix(17);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1187()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = (-1272.3678274040312);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[6][4];
      int int0 = 7;
      double double0 = realMatrixImpl0.getTrace();
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = realMatrixImpl0.multiply(realMatrixImpl0);
      realMatrixImpl1.luDecompose();
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl();
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal column argument
      realMatrixImpl1.getColumn(441);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2352()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      String string0 = realMatrixImpl0.toString();
      RealMatrix realMatrix0 = realMatrixImpl0.scalarAdd(3492.0);
      double[] doubleArray2 = realMatrixImpl0.operate_original(doubleArray0);
      double[][] doubleArray3 = new double[4][0];
      double[] doubleArray4 = new double[6];
      doubleArray4[0] = 3492.0;
      doubleArray4[1] = 3492.0;
      doubleArray4[2] = 3492.0;
      doubleArray4[3] = 3492.0;
      doubleArray4[4] = 3492.0;
      doubleArray4[5] = 3492.0;
      doubleArray3[0] = doubleArray4;
      doubleArray3[1] = doubleArray0;
      doubleArray3[2] = doubleArray2;
      doubleArray3[2] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = null;
      realMatrixImpl1 = new RealMatrixImpl(doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2439()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 1120.0415835170859;
      doubleArray0[1] = 1120.0415835170859;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = 0.0;
      double[][] doubleArray1 = new double[1][9];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1, false);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Matrices are not multiplication compatible.
      realMatrixImpl1.preMultiply((RealMatrix) realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1790()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      double[] doubleArray1 = new double[4];
      doubleArray1[0] = 4768.0;
      doubleArray1[1] = 4768.0;
      doubleArray1[2] = (-1393.36485265588);
      doubleArray1[3] = 2.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = 2.0;
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray2);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // matrix is singular
      realMatrixImpl0.luDecompose();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test839()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.transpose();
      double[][] doubleArray1 = new double[6][9];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      double[][] doubleArray2 = new double[6][9];
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray2);
      RealMatrix realMatrix1 = realMatrixImpl1.scalarMultiply((-1.0));
      double[] doubleArray3 = realMatrixImpl1.operate(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Matrices are not multiplication compatible.
      realMatrixImpl1.multiply(realMatrix0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test107()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 1.0E-11;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = (-1.0);
      doubleArray0[3] = 1.0;
      doubleArray0[4] = 0.0;
      doubleArray0[5] = 3804.2090465;
      doubleArray0[6] = 0.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.transpose();
      double[][] doubleArray1 = new double[5][4];
      doubleArray1[0] = doubleArray0;
      double[] doubleArray2 = new double[9];
      doubleArray2[0] = 1.0E-11;
      doubleArray2[1] = 0.0;
      doubleArray2[2] = 0.0;
      doubleArray2[3] = (-1.0);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = 0.0;
      doubleArray2[6] = 0.0;
      doubleArray2[7] = 0.0;
      doubleArray2[8] = 0.0;
      doubleArray1[1] = doubleArray2;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      RealMatrix realMatrix1 = realMatrix0.scalarMultiply(3804.2090465);
      double[] doubleArray3 = realMatrix0.operate(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Matrices are not multiplication compatible.
      realMatrixImpl0.multiply(realMatrix0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1170()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl();
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = 7.911360232578943;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl1.operate(doubleArray0);
      int int0 = 915;
      int int1 = (-2010);
      RealMatrixImpl realMatrixImpl2 = null;
      realMatrixImpl2 = new RealMatrixImpl((-2010), 971);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4581()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = 1.0E-11;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[6][1];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl3.operate(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // matrix dimension mismatch
      realMatrixImpl0.add(realMatrixImpl3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2264()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 0.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(4, 4);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = null;
      realMatrixImpl1 = new RealMatrixImpl((-127), 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1828()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[4];
      doubleArray1[0] = 0.0;
      doubleArray1[1] = 702.37623;
      doubleArray1[2] = 1.0;
      doubleArray1[3] = 0.0;
      doubleArray0[0] = doubleArray1;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray1);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0, false);
      double[] doubleArray3 = realMatrixImpl1.operate_original(doubleArray1);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal column argument
      realMatrixImpl0.getColumnMatrix((-543));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1317()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      double[][] doubleArray1 = new double[7][7];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // Matrix is singular.
      realMatrixImpl0.inverse();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test99()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[4];
      doubleArray1[0] = 0.0;
      doubleArray1[1] = 702.37623;
      doubleArray1[2] = 1.0;
      doubleArray1[3] = 0.0;
      doubleArray0[0] = doubleArray1;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray1);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // coefficient matrix is not square
      realMatrixImpl0.inverse();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1460()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 641.0200980203169;
      double[][] doubleArray1 = new double[2][0];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, false);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      int int0 = (-1361);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // invalid row or column index selection
      realMatrixImpl0.getSubMatrix((-1361), (-1361), (-1361), (-1361));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test65()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 3147.1542159;
      doubleArray0[1] = 0.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[1][7];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1, false);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Incorrect row dimension
      realMatrixImpl1.solve((RealMatrix) realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test726()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (double) (-2702);
      doubleArray0[1] = (double) (-2702);
      double[][] doubleArray1 = new double[2][9];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      int int0 = realMatrixImpl0.hashCode();
      double[][] doubleArray3 = realMatrixImpl0.getData();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.getPermutation();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1951()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      doubleArray0[0] = (-1297.302932135194);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[2][4];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      boolean boolean0 = realMatrixImpl0.isSingular();
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(doubleArray0);
      int int0 = realMatrixImpl3.hashCode();
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // matrix dimension mismatch
      realMatrixImpl0.subtract(realMatrixImpl1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3681()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[2][5];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (-499.5);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0, true);
      int int0 = realMatrixImpl1.getRowDimension();
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray1);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // invalid row or column index selection
      realMatrixImpl0.getSubMatrix(2, 2720, 2720, 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2416()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[2][3];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0[0]);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.preMultiply(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1043()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[8][6];
      double[] doubleArray1 = new double[4];
      doubleArray1[0] = 0.0;
      doubleArray1[1] = 0.0;
      doubleArray1[2] = (-140.02738621067);
      doubleArray1[3] = 0.0;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[5];
      doubleArray2[0] = 0.0;
      doubleArray2[1] = (-140.02738621067);
      doubleArray2[2] = 0.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      RealMatrix realMatrix0 = realMatrixImpl0.transpose();
      int int0 = 4;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(4, 4);
      double[] doubleArray3 = realMatrixImpl1.operate(doubleArray1);
      RealMatrixImpl realMatrixImpl2 = null;
      realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2189()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 3148.741;
      doubleArray0[1] = 3148.741;
      doubleArray0[2] = (-609.0860816881882);
      doubleArray0[3] = 1.0;
      doubleArray0[4] = (-1.0);
      double[][] doubleArray1 = new double[3][4];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.getPermutation();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4473()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 1.0E-11;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1.0);
      double[][] doubleArray1 = new double[5][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.add(realMatrixImpl1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3297()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 1.0E-11;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 0.0;
      double[][] doubleArray1 = new double[1][8];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.add(realMatrixImpl1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2806()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 1.0E-11;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1.0);
      double[][] doubleArray1 = new double[1][3];
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = 0.0;
      doubleArray1[0] = doubleArray2;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray2);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.add(realMatrixImpl1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2262()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      double double0 = 0.0;
      doubleArray0[0] = 0.0;
      double[][] doubleArray1 = new double[1][9];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      int int0 = 1;
      int int1 = 1290;
      int int2 = 2560;
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // matrix entry does not exist
      realMatrixImpl0.getEntry(1290, 2560);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2165()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-1.0);
      doubleArray0[1] = 1.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = 0.0;
      double[][] doubleArray1 = new double[6][2];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.getPermutation();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1852()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-1.0);
      doubleArray0[1] = 1.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = 0.0;
      double[][] doubleArray1 = new double[1][4];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      int[] intArray0 = new int[0];
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.subtract((RealMatrix) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test117719()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[2][2];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0, true);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0, true);
      double[] doubleArray1 = new double[2];
      doubleArray1[0] = 0.0;
      doubleArray1[0] = 0.0;
      double[] doubleArray2 = realMatrixImpl1.operate_original(doubleArray1);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray3 = realMatrixImpl2.operate(doubleArray1);
      RealMatrix realMatrix0 = realMatrixImpl1.copy();
      RealMatrix realMatrix1 = realMatrixImpl1.copy();
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // matrix is singular
      realMatrixImpl0.luDecompose();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1072()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[2][2];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0, true);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0, true);
      double[] doubleArray1 = new double[2];
      doubleArray1[0] = 0.0;
      doubleArray1[1] = 0.0;
      double[] doubleArray2 = realMatrixImpl1.operate_original(doubleArray1);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray3 = realMatrixImpl2.operate(doubleArray1);
      RealMatrix realMatrix0 = realMatrixImpl1.copy();
      RealMatrix realMatrix1 = realMatrixImpl1.copy();
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // matrix is singular
      realMatrixImpl0.luDecompose();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test635()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-5199.31579);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = 0.0;
      double[][] doubleArray1 = new double[2][7];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      realMatrixImpl0.parity = 7;
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.preMultiply(doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4157()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      double[][] doubleArray1 = new double[4][1];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      double[] doubleArray3 = new double[6];
      double[][] doubleArray4 = new double[9][4];
      doubleArray4[0] = doubleArray2;
      doubleArray4[1] = doubleArray2;
      doubleArray4[2] = doubleArray0;
      doubleArray4[3] = doubleArray2;
      doubleArray4[5] = doubleArray3;
      double[] doubleArray5 = realMatrixImpl0.operate(doubleArray2);
      RealMatrixImpl realMatrixImpl1 = null;
      realMatrixImpl1 = new RealMatrixImpl(doubleArray4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1791()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      double[][] doubleArray1 = new double[4][1];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      double[] doubleArray3 = new double[6];
      doubleArray3[0] = Double.NaN;
      doubleArray3[1] = 0.0;
      doubleArray3[2] = 1682.4;
      doubleArray3[3] = 1.0E-11;
      doubleArray3[4] = (-570.393097);
      doubleArray3[5] = (-4.9E-324);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.preMultiply(doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6359()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[13];
      doubleArray0[7] = (-1191.21785);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl();
      double[][] doubleArray1 = new double[1][0];
      doubleArray1[0] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl1.copy();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4484()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[4][2];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // Matrix is singular.
      realMatrixImpl1.solve((RealMatrix) realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1926()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(Double.POSITIVE_INFINITY);
      double double0 = realMatrixImpl0.getTrace();
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      Object object0 = new Object();
      boolean boolean0 = realMatrixImpl0.equals(object0);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // matrix is singular
      realMatrixImpl0.getLUMatrix();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1847()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      double[][] doubleArray1 = new double[6][9];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(2290.915177);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      double double0 = realMatrixImpl0.getDeterminant();
      int int0 = 1;
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrixImpl0.getRow(12);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1156()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[1] = 0.0;
      double[][] doubleArray1 = new double[3][9];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, false);
      RealMatrix realMatrix0 = realMatrixImpl0.transpose();
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrixImpl0.getRowMatrix((-5));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1801()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      double[][] doubleArray1 = new double[4][0];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      boolean boolean0 = realMatrixImpl0.isSquare();
      int int0 = (-3);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // LU decomposition requires that the matrix be square.
      realMatrixImpl0.getLUMatrix();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1641()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[1][0];
      double[] doubleArray2 = new double[7];
      doubleArray2[0] = (-3409.989792811);
      doubleArray2[1] = (-2466.92);
      doubleArray2[2] = 3254.8;
      doubleArray2[3] = 2519203.8400000003;
      doubleArray2[4] = 1.0;
      doubleArray2[5] = 569.0;
      doubleArray2[6] = (-917.4521992854);
      doubleArray1[0] = doubleArray2;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray3 = realMatrixImpl1.operate(doubleArray2);
      int[] intArray0 = new int[2];
      intArray0[0] = (-6);
      intArray0[1] = 11;
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // matrix dimension mismatch
      realMatrixImpl0.getSubMatrix(intArray0, intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2934()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[1] = (-513.82113683636);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = new double[6];
      doubleArray1[0] = 0.0;
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-1587.2));
      RealMatrix realMatrix1 = realMatrix0.transpose();
      RealMatrix realMatrix2 = realMatrix1.scalarMultiply(0.0);
      doubleArray1[2] = (-513.82113683636);
      double[] doubleArray2 = realMatrix1.operate(doubleArray0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrix1.preMultiply((RealMatrix) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2146()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[1] = (-513.82113683636);
      double[][] doubleArray1 = new double[5][7];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      String string0 = realMatrixImpl0.toString();
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      double[][] doubleArray3 = new double[2][3];
      doubleArray3[0] = doubleArray0;
      doubleArray3[1] = doubleArray2;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray3, true);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.solve((RealMatrix) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8489()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[2][4];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      double[] doubleArray2 = new double[6];
      doubleArray2[0] = 0.0;
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(2519203.8400000003);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal column argument
      realMatrixImpl0.getColumnMatrix(4965);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7595()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[2][4];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-1.0));
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      double[] doubleArray3 = realMatrix0.operate(doubleArray2);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // matrix is not square
      realMatrix0.getTrace();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1395()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = (-2689.94902);
      doubleArray0[1] = 1718.8590775;
      doubleArray0[2] = 0.0;
      double[][] doubleArray1 = new double[4][1];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      boolean boolean0 = realMatrixImpl0.isSingular();
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(1505, 1505);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // matrix dimension mismatch
      realMatrixImpl0.add(realMatrixImpl1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7257()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[8][0];
      double[] doubleArray2 = new double[6];
      doubleArray2[0] = 0.0;
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-1587.2));
      doubleArray2[2] = (-513.82113683636);
      doubleArray2[3] = (-513.82113683636);
      doubleArray1[0] = doubleArray2;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      double[] doubleArray3 = new double[8];
      doubleArray3[0] = (-513.82113683636);
      RealMatrixImpl realMatrixImpl1 = (RealMatrixImpl)realMatrixImpl0.transpose();
      doubleArray3[1] = (-1587.2);
      doubleArray3[2] = (-513.82113683636);
      doubleArray0[3] = (-513.82113683636);
      doubleArray3[4] = (-1587.2);
      double[] doubleArray4 = realMatrixImpl1.operate(doubleArray2);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // LU decomposition requires that the matrix be square.
      realMatrixImpl1.getLUMatrix();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7199()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      double[][] doubleArray1 = new double[2][0];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      RealMatrixImpl realMatrixImpl1 = (RealMatrixImpl)realMatrixImpl0.scalarMultiply(0.0);
      boolean boolean0 = realMatrixImpl1.isSingular();
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      double[][] doubleArray3 = realMatrixImpl0.getData();
      RealMatrixImpl realMatrixImpl2 = (RealMatrixImpl)realMatrixImpl0.copy();
      double[] doubleArray4 = realMatrixImpl1.operate_original(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal column argument
      realMatrixImpl1.getColumnMatrix(32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7066()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[1] = (-513.82113683636);
      double[][] doubleArray1 = new double[4][4];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, false);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-513.82113683636));
      RealMatrix realMatrix1 = realMatrixImpl0.scalarAdd((-513.82113683636));
      RealMatrix realMatrix2 = realMatrixImpl0.scalarMultiply(0.0);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // LU decomposition requires that the matrix be square.
      realMatrixImpl0.luDecompose();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test599()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      double[][] doubleArray1 = new double[6][4];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-533.77946));
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      String string0 = realMatrixImpl0.toString();
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrixImpl0.getRowMatrix((-616));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6179()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[5] = (-1587.2);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[1][5];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl2 = (RealMatrixImpl)realMatrixImpl1.scalarMultiply((-513.82113683636));
      int[] intArray0 = new int[6];
      intArray0[0] = 4977;
      intArray0[1] = 0;
      intArray0[2] = (-2310);
      intArray0[3] = 3253;
      double[] doubleArray3 = realMatrixImpl2.operate_original(doubleArray0);
      intArray0[4] = 10;
      intArray0[5] = 11;
      realMatrixImpl2.permutation = intArray0;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // matrix dimension mismatch
      realMatrixImpl1.subtract(realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6029()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[1][5];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl2 = (RealMatrixImpl)realMatrixImpl1.scalarMultiply(815536.9083866706);
      double[] doubleArray3 = realMatrixImpl2.operate_original(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // matrix dimension mismatch
      realMatrixImpl2.subtract(realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7432()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[2] = (-1587.2);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[1][5];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl1.scalarMultiply(815536.9083866706);
      double[] doubleArray3 = realMatrixImpl1.operate(doubleArray2);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // LU decomposition requires that the matrix be square.
      realMatrixImpl0.getLUMatrix();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4022()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[1][5];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl1.scalarMultiply(815536.9083866706);
      double[] doubleArray3 = realMatrixImpl1.operate(doubleArray2);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal column argument
      realMatrix0.getColumnMatrix((-2613));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1108()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[10];
      doubleArray0[0] = (-1191.21785);
      double[][] doubleArray1 = new double[2][5];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      String string0 = realMatrixImpl0.toString();
      double[] doubleArray2 = realMatrixImpl0.operate_original(doubleArray0);
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray0);
      double[] doubleArray4 = realMatrixImpl0.operate_original(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = null;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.add((RealMatrixImpl) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6884()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      double[][] doubleArray1 = new double[2][0];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-1907.580101873244));
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // LU decomposition requires that the matrix be square.
      realMatrixImpl0.getLUMatrix();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7930()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      double[][] doubleArray1 = new double[2][0];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(2385.3601199);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // LU decomposition requires that the matrix be square.
      realMatrixImpl0.getLUMatrix();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9736()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = (-513.82113683636);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      int int0 = realMatrixImpl0.hashCode();
      double[][] doubleArray1 = new double[5][6];
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      realMatrixImpl1.parity = 3062;
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(0.5);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate_original(doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9656()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = (-513.82113683636);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      int int0 = realMatrixImpl0.hashCode();
      double[][] doubleArray1 = new double[5][6];
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      realMatrixImpl1.parity = 3062;
      RealMatrixImpl realMatrixImpl2 = (RealMatrixImpl)realMatrixImpl1.scalarMultiply((-513.82113683636));
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // invalid row or column index selection
      realMatrixImpl2.setSubMatrix(doubleArray1, 4984, 3062);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test931_dup1()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      double[][] doubleArray1 = new double[4][5];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      int int0 = (-338);
      int int1 = (-708);
      RealMatrixImpl realMatrixImpl1 = null;
      realMatrixImpl1 = new RealMatrixImpl((-338), (-708));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5688()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[2][8];
      double[] doubleArray1 = new double[7];
      doubleArray1[0] = (-435.903005286);
      doubleArray1[1] = 2.0;
      doubleArray1[2] = 2519203.8400000003;
      doubleArray1[3] = (-3243.20059932);
      doubleArray1[4] = Double.NEGATIVE_INFINITY;
      doubleArray1[5] = 1.0E-11;
      doubleArray1[6] = 136.7627683299;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[7];
      doubleArray2[0] = (-435.903005286);
      doubleArray2[1] = 1.0E-11;
      doubleArray2[2] = 2.0;
      doubleArray2[3] = 1.0E-11;
      doubleArray2[4] = (-3243.20059932);
      doubleArray2[5] = 2.0;
      doubleArray2[6] = 0.0;
      doubleArray0[1] = doubleArray2;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      RealMatrix realMatrix1 = realMatrixImpl0.add(realMatrix0);
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray1);
      String string0 = realMatrixImpl0.toString();
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // invalid row or column index selection
      realMatrixImpl0.getSubMatrix((-66), 1, (-66), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1203()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      double[][] doubleArray1 = new double[3][8];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      int int0 = realMatrixImpl0.hashCode();
      int int1 = realMatrixImpl0.hashCode();
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(1.0E-11);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // matrix is not square
      realMatrixImpl0.getTrace();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test39()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl();
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2002.3);
      double[][] doubleArray1 = new double[2][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      realMatrixImpl0.setSubMatrix(doubleArray1, 0, 0);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // matrix is singular
      realMatrixImpl0.luDecompose();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5579()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl();
      double[][] doubleArray1 = new double[7][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray1, false);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-2127.49));
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl3.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrixImpl2.getRow(2725);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5537()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[10];
      doubleArray0[0] = (-1191.21785);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[7][9];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray1);
      RealMatrix realMatrix0 = realMatrixImpl2.scalarMultiply((-1191.21785));
      double[] doubleArray2 = realMatrix0.operate(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Matrices are not multiplication compatible.
      realMatrixImpl1.multiply(realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6794()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = (-513.82113683636);
      double[][] doubleArray1 = new double[6][1];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.preMultiply(doubleArray0);
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // invalid row or column index selection
      realMatrixImpl0.setSubMatrix(doubleArray1, 2581, (-974));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      double double0 = 0.0;
      doubleArray0[0] = 0.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double double1 = realMatrixImpl0.getTrace();
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      int int0 = 0;
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // matrix is singular
      realMatrixImpl0.getLUMatrix();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6840()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[1] = (-513.82113683636);
      double[][] doubleArray1 = new double[3][4];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      boolean boolean0 = realMatrixImpl0.isSingular();
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-513.82113683636));
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      int[] intArray0 = new int[8];
      intArray0[0] = 4996;
      intArray0[1] = 4987;
      intArray0[2] = 4987;
      intArray0[3] = 3687;
      intArray0[6] = 4991;
      double[] doubleArray3 = realMatrix0.operate(doubleArray0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrix0.getSubMatrix((int[]) null, intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test85()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = 0.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(1307.9);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      double[] doubleArray2 = new double[7];
      doubleArray2[0] = 0.0;
      doubleArray2[1] = 1307.9;
      doubleArray2[2] = 1307.9;
      doubleArray2[3] = 0.0;
      doubleArray2[4] = 1307.9;
      doubleArray2[5] = 0.0;
      doubleArray2[6] = 1307.9;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray2);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // matrix dimension mismatch
      realMatrixImpl0.add(realMatrixImpl1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6815()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[3][3];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0, true);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0[1]);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // invalid row or column index selection
      realMatrixImpl0.setSubMatrix(doubleArray0, 1252, 2005);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test803()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[1] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1587.2);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[6][8];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      double[] doubleArray2 = new double[6];
      doubleArray2[0] = 10.0;
      doubleArray2[1] = 1.0E-11;
      doubleArray2[2] = 0.5;
      doubleArray2[3] = (-3192.5340104922);
      doubleArray2[4] = 896.957244654;
      doubleArray2[5] = (-4.9E-324);
      doubleArray1[5] = doubleArray2;
      realMatrixImpl0.data = doubleArray1;
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-1587.2));
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // invalid row or column index selection
      realMatrixImpl0.getSubMatrix((-3053), (-1), 11, (-799));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3022()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = (-1.0);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = (RealMatrixImpl)realMatrixImpl0.copy();
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl3 = (RealMatrixImpl)realMatrixImpl2.copy();
      RealMatrixImpl realMatrixImpl4 = (RealMatrixImpl)realMatrixImpl1.preMultiply((RealMatrix) realMatrixImpl0);
      double[] doubleArray1 = realMatrixImpl1.operate(doubleArray0);
      realMatrixImpl1.luDecompose();
      double[] doubleArray2 = realMatrixImpl1.preMultiply(doubleArray0);
      int int0 = realMatrixImpl2.hashCode();
      RealMatrixImpl realMatrixImpl5 = new RealMatrixImpl(doubleArray1);
      RealMatrixImpl realMatrixImpl6 = (RealMatrixImpl)realMatrixImpl5.scalarMultiply((-1.0));
      double[] doubleArray3 = realMatrixImpl1.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl7 = new RealMatrixImpl(4963, 242);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      realMatrixImpl7.scalarMultiply(2244.704500578182);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1655()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(0.0);
      RealMatrixImpl realMatrixImpl1 = realMatrixImpl0.add(realMatrixImpl0);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      double[][] doubleArray2 = new double[8][1];
      double[] doubleArray3 = new double[2];
      doubleArray3[0] = (-1.0);
      doubleArray3[1] = (-1.0);
      doubleArray2[0] = doubleArray3;
      doubleArray2[1] = doubleArray0;
      double[] doubleArray4 = new double[4];
      doubleArray4[0] = (-1.0);
      doubleArray4[1] = 0.0;
      doubleArray4[3] = 0.0;
      doubleArray2[2] = doubleArray4;
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(4978, 4978);
      double[] doubleArray5 = realMatrixImpl0.operate_original(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // matrix is singular
      realMatrixImpl2.getLUMatrix();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1090()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (-513.82113683636);
      doubleArray0[2] = 0.0;
      double[][] doubleArray1 = new double[1][2];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-513.82113683636));
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Matrices are not multiplication compatible.
      realMatrixImpl0.multiply((RealMatrix) realMatrixImpl1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test278()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl();
      double[] doubleArray0 = new double[5];
      double[][] doubleArray1 = new double[1][5];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.solve((RealMatrix) realMatrixImpl1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test81()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = (-1.0);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      RealMatrix realMatrix1 = realMatrixImpl0.preMultiply(realMatrix0);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      realMatrixImpl0.luDecompose();
      double[] doubleArray2 = new double[7];
      doubleArray2[0] = (-1.0);
      doubleArray2[1] = (-1.0);
      doubleArray2[2] = (-1.0);
      doubleArray2[3] = (-1.0);
      doubleArray2[4] = (-1.0);
      doubleArray2[5] = (-1.0);
      doubleArray2[6] = (-1.0);
      realMatrixImpl0.permutation = null;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.preMultiply(doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5713()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[1][5];
      double[] doubleArray1 = new double[2];
      doubleArray1[0] = 0.0;
      doubleArray1[1] = (-230.85075935497593);
      doubleArray0[0] = doubleArray1;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-3196.68462641));
      RealMatrix realMatrix1 = realMatrixImpl0.add((RealMatrix) realMatrixImpl0);
      double[] doubleArray2 = realMatrixImpl0.operate_original(doubleArray1);
      int int0 = realMatrixImpl0.getColumnDimension();
      double[] doubleArray3 = realMatrix1.operate(doubleArray1);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrix1.getRow(2051);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4633()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarAdd(0.0);
      RealMatrix realMatrix1 = realMatrixImpl0.scalarMultiply(2519203.8400000003);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      int int0 = realMatrixImpl0.getRowDimension();
      double[] doubleArray2 = new double[0];
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray2);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.add(realMatrixImpl1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1746()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[1][5];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-3196.68462641));
      RealMatrix realMatrix1 = realMatrixImpl0.subtract(realMatrix0);
      RealMatrixImpl realMatrixImpl1 = (RealMatrixImpl)realMatrixImpl0.add(realMatrix1);
      RealMatrixImpl realMatrixImpl2 = realMatrixImpl1.add(realMatrixImpl0);
      int int0 = realMatrixImpl0.getColumnDimension();
      double[] doubleArray1 = realMatrixImpl1.operate(doubleArray0[0]);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // constant vector has wrong length
      realMatrixImpl1.solve(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1226()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = 460.16765723784806;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      realMatrixImpl0.parity = (-1);
      RealMatrix realMatrix0 = realMatrixImpl0.getLUMatrix();
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray1);
      RealMatrix realMatrix1 = realMatrixImpl0.scalarAdd(460.16765723784806);
      int int0 = 0;
      double[] doubleArray3 = realMatrixImpl0.getRow(0);
      int[] intArray0 = realMatrixImpl0.getPermutation();
      double[][] doubleArray4 = realMatrixImpl0.getData();
      RealMatrix realMatrix2 = realMatrixImpl0.subtract(realMatrix0);
      double[][] doubleArray5 = realMatrixImpl0.getDataRef();
      boolean boolean0 = realMatrixImpl0.isSingular();
      Object object0 = new Object();
      boolean boolean1 = realMatrixImpl0.equals(object0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray4, true);
      int int1 = realMatrixImpl1.hashCode();
      RealMatrixImpl realMatrixImpl2 = realMatrixImpl0.multiply(realMatrixImpl1);
      boolean boolean2 = realMatrixImpl0.isSingular();
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrixImpl1.getRowMatrix(1618);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15171()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(303, 303);
      double[][] doubleArray0 = new double[1][3];
      realMatrixImpl0.data = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(303, 303);
      double double0 = realMatrixImpl1.getTrace();
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = new double[3];
      doubleArray1[1] = (double) 303;
      doubleArray1[2] = (-200.7668);
      double[] doubleArray2 = realMatrixImpl2.operate(doubleArray1);
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray3 = realMatrixImpl3.operate(doubleArray2);
      Object object0 = new Object();
      double[] doubleArray4 = realMatrixImpl0.operate(doubleArray0[0]);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // matrix dimension mismatch
      realMatrixImpl1.subtract(realMatrixImpl0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6827()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(303, 303);
      double[] doubleArray0 = new double[16];
      doubleArray0[0] = (double) 303;
      double[][] doubleArray1 = new double[1][3];
      doubleArray1[0] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(realMatrixImpl0.data);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray2);
      boolean boolean0 = realMatrixImpl0.isSquare();
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // coefficient matrix is not square
      realMatrixImpl0.inverse();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4549()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[6][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl1.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(doubleArray1, true);
      double[] doubleArray3 = realMatrixImpl1.operate_original(doubleArray2);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // constant vector has wrong length
      realMatrixImpl3.solve(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3535()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrix0.operate(doubleArray0);
      double[] doubleArray2 = realMatrixImpl2.operate(doubleArray0);
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(doubleArray0);
      boolean boolean0 = realMatrixImpl2.isSquare();
      int int0 = realMatrixImpl0.hashCode();
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // invalid row or column index selection
      realMatrixImpl1.getSubMatrix((-1), (-1), 31, 31);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3237()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      double[] doubleArray1 = realMatrixImpl0.operate_original(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[][] doubleArray2 = new double[1][2];
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray3 = realMatrix0.operate(doubleArray1);
      double[] doubleArray4 = realMatrixImpl2.operate(doubleArray1);
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(doubleArray2);
      RealMatrixImpl realMatrixImpl4 = new RealMatrixImpl(doubleArray0);
      boolean boolean0 = realMatrixImpl2.isSquare();
      RealMatrix realMatrix1 = realMatrixImpl4.multiply((RealMatrix) realMatrixImpl3);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Matrices are not multiplication compatible.
      realMatrix0.preMultiply(realMatrix1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5873()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[2][5];
      double[] doubleArray1 = new double[7];
      doubleArray1[1] = 0.0;
      doubleArray1[3] = 0.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0, true);
      double[][] doubleArray2 = new double[7][8];
      doubleArray2[0] = doubleArray1;
      doubleArray2[1] = doubleArray1;
      doubleArray2[2] = doubleArray1;
      doubleArray2[3] = doubleArray1;
      doubleArray2[4] = doubleArray1;
      doubleArray2[5] = doubleArray1;
      doubleArray2[6] = doubleArray1;
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray2);
      boolean boolean0 = realMatrixImpl0.isSquare();
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(doubleArray2);
      double[] doubleArray3 = realMatrixImpl3.operate(doubleArray1);
      RealMatrixImpl realMatrixImpl4 = new RealMatrixImpl();
      RealMatrixImpl realMatrixImpl5 = new RealMatrixImpl();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl2.add((RealMatrix) realMatrixImpl5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1784()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[2][5];
      double[] doubleArray1 = new double[7];
      doubleArray1[2] = 0.0;
      doubleArray1[3] = 0.3654170068914022;
      doubleArray1[4] = (-3036.449688);
      doubleArray1[5] = 78.3;
      doubleArray1[6] = 0.0;
      doubleArray0[0] = doubleArray1;
      doubleArray0[1] = doubleArray1;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      boolean boolean0 = realMatrixImpl0.isSquare();
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray1);
      boolean boolean1 = realMatrixImpl0.isSingular();
      RealMatrix realMatrix0 = realMatrixImpl0.scalarAdd(Double.NEGATIVE_INFINITY);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // coefficient matrix is not square
      realMatrixImpl0.solve(realMatrix0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test296()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[2][5];
      double[] doubleArray1 = new double[7];
      doubleArray1[1] = 0.0;
      doubleArray1[2] = 0.0;
      doubleArray1[3] = 1.0;
      doubleArray1[4] = (-3036.449688);
      doubleArray1[5] = 78.33831911127;
      doubleArray1[6] = 0.0;
      doubleArray0[0] = doubleArray1;
      doubleArray0[1] = doubleArray1;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray2 = realMatrixImpl0.operate_original(doubleArray1);
      boolean boolean0 = realMatrixImpl0.isSquare();
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray2);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarAdd(Double.NEGATIVE_INFINITY);
      // Declared exception: org.apache.commons.math.linear.InvalidMatrixException
      // coefficient matrix is not square
      realMatrixImpl0.solve(realMatrix0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5998()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      double[][] doubleArray1 = new double[7][3];
      doubleArray1[0] = doubleArray0;
      double[] doubleArray2 = new double[7];
      doubleArray2[0] = (-1.0);
      doubleArray2[1] = 0.0;
      doubleArray2[2] = 2114.213242431186;
      doubleArray2[5] = 7011.727335028;
      doubleArray2[6] = 187.0787171;
      doubleArray1[1] = doubleArray2;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      RealMatrix realMatrix0 = realMatrixImpl0.transpose();
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray3 = realMatrixImpl0.preMultiply(doubleArray0);
      double[] doubleArray4 = realMatrixImpl0.operate(doubleArray0);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal row argument
      realMatrixImpl0.getRow(1305);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3799()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(1.0E-11);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.operate(doubleArray0);
      RealMatrix realMatrix1 = realMatrixImpl0.scalarMultiply(1.0E-11);
      // Declared exception: org.apache.commons.math.linear.MatrixIndexException
      // illegal column argument
      realMatrix0.getColumn(4713);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}