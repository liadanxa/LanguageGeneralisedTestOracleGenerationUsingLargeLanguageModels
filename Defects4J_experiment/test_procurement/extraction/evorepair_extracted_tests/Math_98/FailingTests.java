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

public class FailingTests {

public void test26286()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[6][5];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = new double[5];
      RealMatrix realMatrix0 = realMatrixImpl0.scalarAdd(5532.415139874);
      doubleArray1[0] = 5532.415139874;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrix0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test931()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[7][5];
      double[] doubleArray1 = new double[5];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      int int0 = 588;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(588, 588);
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 588;
      doubleArray0[1] = (double) 588;
      doubleArray0[2] = (double) 588;
      doubleArray0[3] = (-2113.8783128014416);
      double double0 = (-1278.7804345412742);
      doubleArray0[4] = (-1278.7804345412742);
      doubleArray0[5] = (double) 588;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6118()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22308()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[7] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22233()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray0[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      doubleArray2[3] = (double) 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[9][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22101()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray0[3] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      int[] intArray0 = new int[5];
      intArray0[0] = 1406;
      intArray0[1] = 4;
      intArray0[2] = 5;
      intArray0[3] = (-896);
      intArray0[4] = (-4326);
      realMatrixImpl1.permutation = intArray0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22020()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 0.0;
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = 0.0;
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = 0.0;
      doubleArray2[4] = (-316.2138687538371);
      doubleArray2[5] = 0.0;
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[6] = doubleArray0;
      doubleArray1[7] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22011()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      RealMatrix realMatrix0 = realMatrixImpl0.getRowMatrix(0);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 0.0;
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[4];
      intArray0[0] = 0;
      intArray0[1] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21949()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray0[3] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21878()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.0);
      doubleArray0[0] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.0);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21718()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      realMatrixImpl0.data = doubleArray1;
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[7] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21710()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      doubleArray2[3] = (double) 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[9][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21473()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[6] = 0.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray0[4] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21391()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.023117732);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.023117732);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.023117732);
      doubleArray2[5] = (-2001.023117732);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21384()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.023117732);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.023117732);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.023117732);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.023117732);
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21365()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-1737.0);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[6] = 0.0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      boolean boolean0 = realMatrixImpl0.isSingular();
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-1737.0);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-1737.0);
      doubleArray2[5] = (-1737.0);
      doubleArray2[6] = 2160.0225431175;
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21298()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-1737.0);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-1737.0);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-1737.0);
      doubleArray2[5] = (-1737.0);
      doubleArray2[6] = 2160.0225431175;
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21165()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21094()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[7] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      doubleArray2[3] = (double) 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[9][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20687()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 0.0;
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[4];
      intArray0[0] = 0;
      intArray0[1] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20558()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[6] = (-1737.0);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-1737.0);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-1737.0);
      doubleArray2[5] = (-1737.0);
      doubleArray2[6] = 2160.0225431175;
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20206()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.023117732);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.023117732);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.023117732);
      doubleArray2[4] = 0.0;
      doubleArray2[5] = (-2001.023117732);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      doubleArray2[3] = (double) 23;
      intArray0[1] = 23;
      intArray0[2] = 23;
      intArray0[3] = 23;
      intArray0[4] = 23;
      intArray0[5] = 23;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19829()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.0);
      doubleArray0[3] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.0);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19808()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[7] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19733()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-1737.0);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-1737.0);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-1737.0);
      doubleArray2[5] = (-1737.0);
      doubleArray2[6] = 2160.0225431175;
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19714()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.023117732);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.023117732);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.023117732);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.023117732);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19568()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[7] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19397()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray0[3] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19080()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19045()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17915()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16445()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[7] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15722()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      doubleArray0[3] = (-316.2138687538371);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = (-5407.441208523695);
      doubleArray0[6] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[9][3];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray2[1] = (-5407.441208523695);
      doubleArray2[2] = (-316.2138687538371);
      doubleArray2[3] = (-2001.0231177319572);
      doubleArray2[4] = 1.0;
      doubleArray2[5] = (-2001.0231177319572);
      doubleArray2[6] = 2160.0225431175;
      doubleArray2[7] = (-5407.441208523695);
      doubleArray1[4] = doubleArray2;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[7] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      double[][] doubleArray3 = new double[1][9];
      doubleArray3[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31330()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-5407.441208523695);
      doubleArray0[1] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl1.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36532()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-5407.441208523695);
      doubleArray0[1] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35722()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-5407.441208523695);
      doubleArray0[1] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37083()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-5407.441208523695);
      doubleArray0[1] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarAdd((-5407.441208523695));
      double[] doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38964()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarAdd((-5407.441208523695));
      double[] doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37244()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test41957()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-5407.441208523695);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.preMultiply(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1663()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      double[][] doubleArray1 = new double[1][5];
      double[] doubleArray2 = new double[11];
      doubleArray2[0] = (-2001.0231177319572);
      doubleArray1[0] = doubleArray2;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, false);
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray2);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(1, 1);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl1.operate(doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test864()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[5][5];
      double[] doubleArray1 = new double[9];
      doubleArray1[0] = 1.0;
      doubleArray1[1] = 0.0;
      doubleArray1[2] = (-1.0);
      doubleArray1[3] = 0.0;
      doubleArray1[4] = 0.0;
      double[] doubleArray2 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test80()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (-2001.0231177319572);
      double double0 = (-1385.8084);
      doubleArray0[2] = (-1385.8084);
      doubleArray0[3] = 61.074314;
      double double1 = (-5407.441208523695);
      doubleArray0[4] = (-5407.441208523695);
      doubleArray0[5] = 1.0;
      doubleArray0[6] = (-2038.79);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      int int0 = 0;
      RealMatrix realMatrix0 = realMatrixImpl0.getRowMatrix(0);
      RealMatrix realMatrix1 = realMatrixImpl0.multiply(realMatrix0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test56()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl();
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (-1.0);
      doubleArray0[1] = (-2720.38185);
      doubleArray0[2] = (-3633.10689769);
      doubleArray0[3] = 0.0;
      doubleArray0[4] = 0.0;
      doubleArray0[5] = 1.0E-11;
      doubleArray0[6] = (-469.842);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16742()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(27, 2);
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (double) 27;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16674()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(5, 5);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      RealMatrix realMatrix1 = realMatrixImpl0.copy();
      double double0 = realMatrix1.getDeterminant();
      RealMatrix realMatrix2 = realMatrix0.copy();
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(32, 4);
      RealMatrix realMatrix3 = realMatrix0.copy();
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = (double) 5;
      doubleArray0[1] = (double) 4;
      doubleArray0[2] = 1166.9992;
      doubleArray0[3] = (double) 32;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl1.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16643()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(5, 5);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      RealMatrix realMatrix1 = realMatrixImpl0.copy();
      RealMatrix realMatrix2 = realMatrix0.copy();
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(32, 4);
      RealMatrix realMatrix3 = realMatrix0.copy();
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = (double) 5;
      doubleArray0[1] = (double) 4;
      doubleArray0[2] = 1166.9992;
      doubleArray0[3] = (double) 32;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl1.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16640()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(27, 2);
      String string0 = realMatrixImpl0.toString();
      double[] doubleArray0 = new double[2];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16628()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      double[][] doubleArray1 = new double[16][5];
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16492()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(50, 2);
      double[] doubleArray0 = new double[2];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16425()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(27, 2);
      RealMatrix realMatrix0 = realMatrixImpl0.transpose();
      double[] doubleArray0 = new double[2];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16176()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(1754, 1754);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl1.copy();
      double[] doubleArray1 = realMatrix0.preMultiply(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrix0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16145()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(77, 2);
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (double) 77;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16033()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(27, 2);
      double[][] doubleArray0 = new double[3][4];
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = (double) 2;
      doubleArray1[1] = 3251.0375;
      doubleArray1[2] = (double) 27;
      doubleArray1[3] = 1.0E-11;
      doubleArray1[4] = 1577.8064301;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[7];
      doubleArray2[0] = 1577.8064301;
      doubleArray2[1] = 1577.8064301;
      doubleArray2[2] = 3251.0375;
      doubleArray2[3] = 1577.8064301;
      doubleArray2[4] = (double) 2;
      doubleArray2[5] = 1577.8064301;
      doubleArray2[6] = 3251.0375;
      doubleArray0[1] = doubleArray2;
      double[] doubleArray3 = new double[7];
      doubleArray3[0] = (double) 2;
      doubleArray3[1] = 1.0E-11;
      doubleArray3[2] = 1577.8064301;
      doubleArray3[3] = (double) 2;
      doubleArray3[4] = 1.0E-11;
      doubleArray3[5] = 1577.8064301;
      doubleArray3[6] = 1.0E-11;
      doubleArray0[2] = doubleArray3;
      realMatrixImpl0.lu = doubleArray0;
      double[] doubleArray4 = new double[2];
      doubleArray4[0] = (double) 2;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7578()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(1742, 1742);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix0 = realMatrixImpl1.copy();
      double[] doubleArray1 = realMatrix0.preMultiply(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrix0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8815()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(32, 2);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      double[] doubleArray0 = new double[2];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrix0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14686()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(27, 2);
      double[] doubleArray0 = new double[2];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16638()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(8, 2);
      double[] doubleArray0 = new double[2];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16506()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(35, 2);
      double[] doubleArray0 = new double[2];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16664()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(23, 2);
      double[] doubleArray0 = new double[2];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15507()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      double[][] doubleArray1 = new double[3][5];
      doubleArray1[1] = doubleArray1[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, false);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1[1]);
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = 0.0;
      doubleArray2[1] = 0.0;
      double[] doubleArray3 = realMatrixImpl0.operate(doubleArray1[1]);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl1.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16544()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[1][8];
      double[] doubleArray1 = new double[9];
      doubleArray1[0] = (double) 50;
      doubleArray1[1] = (double) 50;
      doubleArray1[2] = (double) 2;
      doubleArray1[3] = (double) 2;
      doubleArray1[4] = (double) 50;
      doubleArray1[5] = (double) 50;
      doubleArray1[6] = (double) 2;
      doubleArray1[7] = (-213.02941963533456);
      doubleArray1[8] = (double) 50;
      doubleArray0[0] = doubleArray1;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0, false);
      double[] doubleArray2 = realMatrixImpl0.operate(doubleArray1);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply(1.0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray0, true);
      RealMatrixImpl realMatrixImpl2 = new RealMatrixImpl(doubleArray0);
      RealMatrix realMatrix1 = realMatrixImpl2.copy();
      RealMatrix realMatrix2 = realMatrixImpl0.getColumnMatrix(2);
      RealMatrix realMatrix3 = realMatrixImpl0.copy();
      RealMatrixImpl realMatrixImpl3 = new RealMatrixImpl(50, 1158);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl3.operate(doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8747()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      double[][] doubleArray1 = new double[2][5];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, false);
      double[] doubleArray2 = new double[8];
      doubleArray2[0] = 0.0;
      doubleArray2[1] = 1.0;
      doubleArray2[2] = 0.0;
      double[] doubleArray3 = new double[2];
      doubleArray3[0] = 0.0;
      doubleArray3[1] = 0.0;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4625()  throws Throwable  {
    try {
      int int0 = 32;
      int int1 = 2;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(32, 2);
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = (double) 32;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3993()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2948()  throws Throwable  {
    try {
      int int0 = 32;
      int int1 = 2;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(32, 2);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (double) 32;
      doubleArray0[1] = (double) 2;
      RealMatrix realMatrix1 = realMatrixImpl0.copy();
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2319()  throws Throwable  {
    try {
      int int0 = 32;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(32, 32);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      double[] doubleArray0 = new double[3];
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrix0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1643()  throws Throwable  {
    try {
      int int0 = 32;
      int int1 = 1;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(32, 1);
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (double) 32;
      doubleArray0[1] = (double) 1;
      doubleArray0[2] = (double) 1;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrix0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test613()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(1, 1);
      double[][] doubleArray0 = realMatrixImpl0.getData();
      boolean boolean0 = realMatrixImpl0.isSingular();
      double[] doubleArray1 = new double[9];
      doubleArray1[0] = (double) 1;
      doubleArray1[1] = (double) 1;
      doubleArray1[2] = 1017.6563681948242;
      doubleArray1[3] = 1779.7359;
      doubleArray1[4] = 1017.6563681948242;
      doubleArray1[5] = (double) 1;
      doubleArray1[6] = (double) 1;
      doubleArray1[7] = (double) 1;
      doubleArray1[8] = (double) 1;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10665()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(1742, 1742);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test103135()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[4][2];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0[0]);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test92042()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[2][1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0[1]);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3379()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = realMatrixImpl0.operate_original(doubleArray0);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl();
      RealMatrix realMatrix0 = realMatrixImpl0.copy();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      realMatrixImpl1.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test873()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 2818.0526705783;
      doubleArray0[1] = 261.8501;
      doubleArray0[2] = 520.216878;
      doubleArray0[3] = 0.0;
      doubleArray0[4] = 0.0;
      doubleArray0[5] = 0.0;
      doubleArray0[6] = 1.0E-11;
      double[][] doubleArray1 = new double[9][0];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      doubleArray1[7] = doubleArray0;
      doubleArray1[8] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test61()  throws Throwable  {
    try {
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(1822, 1822);
      double[][] doubleArray0 = new double[4][3];
      double[] doubleArray1 = new double[4];
      doubleArray1[0] = (double) 1822;
      doubleArray1[1] = (double) 1822;
      doubleArray1[2] = (double) 1822;
      doubleArray1[3] = 0.0;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[7];
      doubleArray2[0] = 20.6391566807;
      doubleArray2[1] = (double) 1822;
      doubleArray2[2] = (double) 1822;
      doubleArray2[3] = 0.0;
      doubleArray2[4] = (double) 1822;
      doubleArray2[5] = (-1.0);
      doubleArray2[6] = 0.0;
      doubleArray0[1] = doubleArray2;
      double[] doubleArray3 = new double[5];
      doubleArray3[0] = 1832.6705622;
      doubleArray3[1] = 20.6391566807;
      doubleArray3[2] = (double) 1822;
      doubleArray3[3] = (-1.0);
      doubleArray3[4] = 0.0;
      doubleArray0[2] = doubleArray3;
      double[] doubleArray4 = new double[5];
      doubleArray4[0] = 0.0;
      doubleArray4[1] = 0.0;
      doubleArray4[2] = 1832.6705622;
      doubleArray4[3] = 1832.6705622;
      doubleArray4[4] = (double) 1822;
      doubleArray0[3] = doubleArray4;
      realMatrixImpl0.lu = doubleArray0;
      double[] doubleArray5 = new double[2];
      doubleArray5[0] = (double) 1822;
      doubleArray5[1] = (double) 1822;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup1()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test119030()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = 1.0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test119015()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      double[][] doubleArray1 = new double[4][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = Double.NaN;
      doubleArray1[2] = doubleArray2;
      doubleArray1[3] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      RealMatrixImpl realMatrixImpl2 = realMatrixImpl0.subtract(realMatrixImpl1);
      int int0 = realMatrixImpl2.hashCode();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test118961()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = new double[1];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1637()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      double[][] doubleArray1 = new double[3][9];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1, true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test738()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 1.0;
      doubleArray0[2] = 175.260835;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup2()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test119156()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[4][2];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0[0]);
      RealMatrix realMatrix0 = realMatrixImpl0.scalarMultiply((-4.9E-324));
      double[] doubleArray1 = new double[1];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1581()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[7][9];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      doubleArray1[6] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23()  throws Throwable  {
    try {
      int int0 = 1089;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(1089, 1089);
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = (double) 1089;
      doubleArray0[1] = (double) 1089;
      doubleArray0[2] = (double) 1089;
      doubleArray0[3] = (double) 1089;
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup3()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test120164()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      double[] doubleArray1 = new double[2];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup4()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test126902()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[] doubleArray1 = new double[1];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test880()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[1][4];
      doubleArray1[0] = doubleArray0;
      realMatrixImpl0.data = doubleArray1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup5()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test116505()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      double[] doubleArray1 = new double[2];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(doubleArray1);
      RealMatrixImpl realMatrixImpl2 = realMatrixImpl0.add(realMatrixImpl1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      doubleArray0[0] = (-1250.647613);
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      double[][] doubleArray1 = new double[6][4];
      double double0 = realMatrixImpl0.getTrace();
      RealMatrixImpl realMatrixImpl1 = new RealMatrixImpl(7, 7);
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl1.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup6()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test117942()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[1];
      double[][] doubleArray1 = new double[1][4];
      doubleArray1[0] = doubleArray0;
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray1);
      double[] doubleArray2 = realMatrixImpl0.operate_original(doubleArray0);
      double[] doubleArray3 = new double[0];
      // Declared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // vector has wrong length
      realMatrixImpl0.operate(doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test98037()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[4][3];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0[1]);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test113225()  throws Throwable  {
    try {
      double[][] doubleArray0 = new double[7][6];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0[1]);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup7()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[0];
      RealMatrixImpl realMatrixImpl0 = new RealMatrixImpl(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      realMatrixImpl0.operate(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}