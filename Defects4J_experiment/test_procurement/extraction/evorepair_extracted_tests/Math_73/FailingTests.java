// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import org.apache.commons.math.analysis.UnivariateRealFunction;
import org.apache.commons.math.analysis.polynomials.PolynomialFunction;
import org.apache.commons.math.analysis.polynomials.PolynomialFunctionLagrangeForm;
import org.apache.commons.math.analysis.polynomials.PolynomialFunctionNewtonForm;
import org.apache.commons.math.analysis.polynomials.PolynomialSplineFunction;
import org.apache.commons.math.analysis.solvers.BrentSolver;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test14763()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction1);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.negate();
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 3.146808798058434);
      PolynomialFunction polynomialFunction5 = polynomialFunction0.polynomialDerivative();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14564()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.negate();
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 3.146808798058434);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14444()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      PolynomialFunction polynomialFunction2 = polynomialFunction0.polynomialDerivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.subtract(polynomialFunction3);
      PolynomialFunction polynomialFunction5 = polynomialFunction3.negate();
      double double1 = polynomialFunction1.value(1.3499794171197937E-7);
      PolynomialFunction polynomialFunction6 = polynomialFunction0.negate();
      double double2 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 3.146808798058434);
      PolynomialFunction polynomialFunction7 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction8 = polynomialFunction0.add(polynomialFunction3);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14065()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.subtract(polynomialFunction2);
      double double1 = polynomialFunction1.value(1.3499794171197937E-7);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.negate();
      double double2 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 3.146808798058434);
      PolynomialFunction polynomialFunction5 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction0.add(polynomialFunction2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14030()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.negate();
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 3.146808798058434);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13717()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.subtract(polynomialFunction2);
      double double1 = polynomialFunction1.value(82.7451);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.negate();
      double double2 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 3.146808798058434);
      PolynomialFunction polynomialFunction5 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction0.add(polynomialFunction2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11284()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.negate();
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 3.146808798058434);
      PolynomialFunction polynomialFunction5 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction0.add(polynomialFunction3);
      PolynomialFunction polynomialFunction7 = polynomialFunction0.negate();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8489()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.negate();
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 3.146808798058434);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.add(polynomialFunction2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15857()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[1] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction1);
      double double0 = 20.259235564806563;
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, 0.0, Double.POSITIVE_INFINITY, 20.259235564806563);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // endpoints do not specify an interval: [2,898.37, -1]
      brentSolver0.solve(2898.370130088005, (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15357()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[2] = Double.POSITIVE_INFINITY;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction1);
      BrentSolver brentSolver1 = new BrentSolver();
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = Double.POSITIVE_INFINITY;
      doubleArray1[1] = (-3222.294379211836);
      doubleArray1[2] = (-3222.294379211836);
      doubleArray1[3] = Double.POSITIVE_INFINITY;
      doubleArray1[4] = (-3222.294379211836);
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.polynomialDerivative();
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction4.derivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction1.multiply(polynomialFunction3);
      PolynomialFunction polynomialFunction6 = polynomialFunction1.add(polynomialFunction4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-3222.294379211836), 30.715851, 0.03783);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13385()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[2] = Double.POSITIVE_INFINITY;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction1);
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = Double.POSITIVE_INFINITY;
      doubleArray1[1] = (-3222.294379211836);
      doubleArray1[2] = (-3222.294379211836);
      doubleArray1[3] = (-3222.294379211836);
      doubleArray1[4] = (-3222.294379211836);
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.polynomialDerivative();
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction4.derivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction1.multiply(polynomialFunction3);
      PolynomialFunction polynomialFunction6 = polynomialFunction1.add(polynomialFunction4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-3222.294379211836), 30.715851, 0.03783);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15377()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1);
      double double0 = polynomialFunction0.value((-2179.271));
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14766()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction1.derivative();
      brentSolver0.resetRelativeAccuracy();
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction1.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14480()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction1.derivative();
      PolynomialFunction polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction1.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13653()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      double double0 = polynomialFunction0.value((-2179.271));
      PolynomialFunction polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction1.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7727()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction1.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15864()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[1] = Double.NaN;
      doubleArray0[2] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.add(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.polynomialDerivative();
      String string0 = polynomialFunction4.toString();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.multiply(polynomialFunction4);
      String string1 = polynomialFunction0.toString();
      double double0 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-54.63215436404131));
      double double1 = polynomialFunction1.value((-54.63215436404131));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=1,753.483, upper=0
      brentSolver0.solve(1.0E-15, 1.0E-15, 1753.483196371803);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15326()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 1.0E-15;
      doubleArray0[1] = 1.0E-15;
      doubleArray0[2] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      double double0 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-79.162));
      double double1 = polynomialFunction1.value((-79.162));
      PolynomialFunction polynomialFunction2 = polynomialFunction0.polynomialDerivative();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=0, upper=0
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 1.0E-15, 1.0E-6, 1.0E-15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14935()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[1] = Double.NaN;
      doubleArray0[2] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.add(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.multiply(polynomialFunction4);
      String string0 = polynomialFunction0.toString();
      double double0 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-54.63215436404131));
      double double1 = polynomialFunction1.value((-54.63215436404131));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=1,753.483, upper=0
      brentSolver0.solve(1.0E-15, 1.0E-15, 1753.483196371803);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15821()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      double double1 = brentSolver0.getFunctionValue();
      double double2 = brentSolver0.solve((-3222.294379211836), (-1.0), (-2627.5462));
      double double3 = brentSolver0.solve((-3222.294379211836), 0.2238563983968133);
      double double4 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-1.0), 1.0355265033170076E-6);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=3.835, initial=0, upper=-0.998
      brentSolver0.solve(3.834525772370764, (-0.9979145064914696), 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14165()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = Double.POSITIVE_INFINITY;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction1);
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = Double.POSITIVE_INFINITY;
      doubleArray1[4] = (-3222.294379211836);
      doubleArray1[2] = (-3222.294379211836);
      doubleArray1[3] = Double.POSITIVE_INFINITY;
      doubleArray1[4] = (-3222.294379211836);
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.polynomialDerivative();
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction4.derivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction1.multiply(polynomialFunction3);
      PolynomialFunction polynomialFunction6 = polynomialFunction1.add(polynomialFunction4);
      double double0 = brentSolver0.solve((-3222.294379211836), 30.715851, 0.03783);
      double double1 = brentSolver1.solve((-3201.1152964), 1654.6487090945163, 0.0);
      double double2 = brentSolver0.solve((-2246.0), 0.03783);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // function values at endpoints do not have different signs.  Endpoints: [-3,222.294, -1,434.89], Values: [-\u221E, -\u221E]
      brentSolver1.solve((-3222.294379211836), (-1434.8902));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14787()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), 709.07303, (-823.4536477829872));
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      double double1 = brentSolver0.getFunctionValue();
      double double2 = brentSolver0.solve((-3222.294379211836), (-1.0), (-2627.5462));
      double double3 = brentSolver0.solve((-3222.294379211836), 0.2238563983968133);
      double double4 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-1.0), 1.0355265033170076E-6);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=-1, upper=3.835
      brentSolver0.solve(1.0355265033170076E-6, 3.834525772370764, (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13445()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = Double.POSITIVE_INFINITY;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction1);
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = Double.POSITIVE_INFINITY;
      doubleArray1[1] = (-3222.294379211836);
      doubleArray1[2] = (-3222.294379211836);
      doubleArray1[3] = Double.POSITIVE_INFINITY;
      doubleArray1[4] = (-3222.294379211836);
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.polynomialDerivative();
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction4.derivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction1.multiply(polynomialFunction3);
      PolynomialFunction polynomialFunction6 = polynomialFunction1.add(polynomialFunction4);
      double double0 = 30.715851;
      double double1 = brentSolver0.solve((-3222.294379211836), 30.715851, 0.03783);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // endpoints do not specify an interval: [\u221E, -1,707.463]
      brentSolver0.solve(Double.POSITIVE_INFINITY, (-1707.4632004209461));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14532()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[2] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-3222.294379211836), Double.POSITIVE_INFINITY, 6.002061458699101E-6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14911()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      doubleArray0[4] = (-3272.01793746763);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver();
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-3272.01793746763), 0.0, (-1525.306));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-3,272.018, initial=-3,272.018, upper=\uFFFD
      brentSolver0.solve((-3272.01793746763), Double.NaN, (-3272.01793746763));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14100()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 440.1559655415671;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(191.39, 1.1504034234051807E12, 440.1559655415671);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11316()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 229.923;
      doubleArray0[0] = 824.0348167068;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 824.0348167068;
      doubleArray1[1] = (-341.7642);
      doubleArray1[2] = 824.0348167068;
      doubleArray1[3] = 229.923;
      doubleArray1[4] = 0.0;
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.add(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction1.polynomialDerivative();
      double double0 = brentSolver0.solve_original(polynomialFunction1, (-3326.86799), 824.0348167068, 400.493386434389);
      double double1 = (-323.499);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // function values at endpoints do not have different signs.  Endpoints: [0, 1,408.423], Values: [824.035, 643,998,933,336.15]
      brentSolver1.solve((UnivariateRealFunction) polynomialFunction1, 0.0, 1408.423);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8843()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      doubleArray0[4] = (-3272.01793746763);
      BrentSolver brentSolver0 = new BrentSolver();
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      double double0 = brentSolver0.solve_original(polynomialFunction0, (-3272.01793746763), 3.207203886912424E-6, (-56.912093375296));
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      String string0 = polynomialFunction2.toString();
      double double1 = 1.0E-15;
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=2,160.531, initial=0, upper=441.44
      brentSolver0.solve(2160.53145, 441.439546525061, 1.0E-15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7106()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[6] = (-3222.294379211836);
      doubleArray0[3] = 0.0;
      doubleArray0[4] = 709.07303;
      doubleArray0[5] = 1725.688975513;
      doubleArray0[6] = 0.0;
      doubleArray0[7] = (-75.28385459407771);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.polynomialDerivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.add(polynomialFunction1);
      double double0 = brentSolver0.solve((-3222.294379211836), 2873.412400052637, 462.189966382);
      double double1 = brentSolver0.solve((-1707.82452393789), 1725.688975513);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1,725.689, initial=-75.284, upper=-75.284
      brentSolver0.solve(1725.688975513, (-75.28385459407771), (-75.28385459407771));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5879()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[6] = 0.0;
      doubleArray0[3] = 0.0;
      doubleArray0[4] = 709.07303;
      doubleArray0[5] = 1725.688975513;
      doubleArray0[6] = 0.0;
      doubleArray0[7] = (-97.91219677933479);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.polynomialDerivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.add(polynomialFunction1);
      PolynomialFunction polynomialFunction5 = polynomialFunction1.add(polynomialFunction3);
      double double0 = brentSolver0.solve(0.0, 1725.688975513, 462.189966382);
      double double1 = brentSolver0.solve((-1707.82452393789), 1725.688975513);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1,725.689, initial=180,884,781.772, upper=0
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, 1725.688975513, 0.0, 1.8088478177150574E8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5767()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = 259.08838858;
      doubleArray0[2] = (-3272.01793746763);
      doubleArray0[3] = 441.439546525061;
      doubleArray0[4] = (-3272.01793746763);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      BrentSolver brentSolver1 = new BrentSolver(univariateRealFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-3272.01793746763), 441.439546525061, (-1464.75729));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5703()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 1.0E-15;
      doubleArray0[1] = 1.0E-15;
      doubleArray0[2] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      double double0 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-79.162));
      double double1 = polynomialFunction1.value((-79.162));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=0, upper=0
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 1.0E-15, 1.0E-6, 1.0E-15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5211()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = 259.08838858;
      doubleArray0[2] = (-3272.01793746763);
      double double0 = 441.439546525061;
      double[] doubleArray1 = new double[7];
      doubleArray1[0] = 259.08838858;
      doubleArray1[1] = (-155.5937908484366);
      doubleArray1[2] = 0.0;
      doubleArray1[3] = 0.0;
      doubleArray1[4] = 441.439546525061;
      doubleArray1[5] = (-3272.01793746763);
      doubleArray1[6] = (-101.05907);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction1);
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction3 = polynomialFunction1.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction2.multiply(polynomialFunction3);
      PolynomialFunction polynomialFunction5 = polynomialFunction1.add(polynomialFunction0);
      int int0 = (-1);
      int int1 = (-1);
      brentSolver0.setMaximalIterationCount((-1));
      // Declared exception: org.apache.commons.math.MaxIterationsExceededException
      // Maximal number of iterations (-1) exceeded
      brentSolver0.solve(15.06860635110799, 441.439546525061, 259.08838858);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4731()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = Double.POSITIVE_INFINITY;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction3);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.multiply(polynomialFunction2);
      PolynomialFunction polynomialFunction6 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction7 = polynomialFunction4.polynomialDerivative();
      PolynomialFunction polynomialFunction8 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction9 = polynomialFunction8.multiply(polynomialFunction0);
      PolynomialFunction polynomialFunction10 = polynomialFunction5.add(polynomialFunction9);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver1.solve(462.189966382, 1230.311176319, 672.304);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4582()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 1.0E-15;
      double double0 = Double.NaN;
      doubleArray0[1] = Double.NaN;
      doubleArray0[2] = (-3222.294379211836);
      double double1 = (-101.05907);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      double double2 = (-1.1504034418304932E12);
      double double3 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-79.162));
      double double4 = polynomialFunction1.value((-79.162));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=\uFFFD, initial=0, upper=0
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, Double.NaN, 1.0E-6, 1.0E-15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4538()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = (-3222.294379211836);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction0.add(polynomialFunction1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3378()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = Double.NaN;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = Double.POSITIVE_INFINITY;
      doubleArray0[4] = 709.07303;
      doubleArray0[5] = 1725.688975513;
      doubleArray0[6] = 0.0;
      doubleArray0[7] = (-101.05907);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double[] doubleArray1 = new double[8];
      doubleArray1[0] = (-101.05907);
      doubleArray1[4] = 0.0;
      doubleArray1[2] = (-101.05907);
      doubleArray1[3] = (-3222.294379211836);
      doubleArray1[4] = 0.0;
      doubleArray1[5] = Double.NaN;
      doubleArray1[6] = Double.NaN;
      doubleArray1[7] = 709.07303;
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.polynomialDerivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction0.add(polynomialFunction1);
      brentSolver0.resetFunctionValueAccuracy();
      double double0 = brentSolver0.solve((-3222.294379211836), 2868.755400558039, 0.0);
      double double1 = brentSolver0.solve((-1707.82452393789), 1725.688975513);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // endpoints do not specify an interval: [1,725.689, -1,707.825]
      brentSolver0.solve(1725.688975513, (-1707.82452393789));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3320()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = 259.08838858;
      doubleArray0[2] = (-3272.01793746763);
      doubleArray0[3] = 441.439546525061;
      doubleArray0[4] = 259.08838858;
      doubleArray0[5] = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      BrentSolver brentSolver1 = new BrentSolver(univariateRealFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-3272.01793746763), 441.439546525061, (-1464.75729));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3171()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = Double.NaN;
      doubleArray0[2] = (-3222.294379211836);
      doubleArray0[3] = Double.POSITIVE_INFINITY;
      doubleArray0[4] = 709.07303;
      double double0 = 1725.688975513;
      doubleArray0[5] = 1725.688975513;
      double double1 = 0.0;
      doubleArray0[6] = 0.0;
      doubleArray0[7] = (-101.05907);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double[] doubleArray1 = new double[8];
      doubleArray1[0] = (-101.05907);
      doubleArray1[4] = 0.0;
      doubleArray1[3] = (-3222.294379211836);
      doubleArray1[4] = 0.0;
      doubleArray1[6] = Double.NaN;
      doubleArray1[7] = 709.07303;
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.polynomialDerivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.add(polynomialFunction1);
      brentSolver0.setMaximalIterationCount((-1));
      double double2 = 462.189966382;
      // Declared exception: org.apache.commons.math.MaxIterationsExceededException
      // Maximal number of iterations (-1) exceeded
      brentSolver0.solve((-3222.294379211836), 2868.755400558039, 462.189966382);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1919()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 24.464245139938296;
      doubleArray0[1] = Double.NaN;
      doubleArray0[2] = (-3222.294379211836);
      double double0 = Double.POSITIVE_INFINITY;
      doubleArray0[3] = Double.POSITIVE_INFINITY;
      doubleArray0[4] = Double.POSITIVE_INFINITY;
      doubleArray0[5] = 1725.688975513;
      doubleArray0[3] = 0.0;
      doubleArray0[7] = (-101.05907);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = 0.0;
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      double double1 = brentSolver0.solve_original(polynomialFunction0, (-101.05907), 1725.688975513, 0.5);
      double double2 = 24.464245139938296;
      double double3 = polynomialFunction1.value(0.5);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=24.464, initial=24.464, upper=\uFFFD
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, 24.464245139938296, Double.NaN, 24.464245139938296);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12785()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(191.39, 1.150403423406084E12, 441.439546525061);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      UnivariateRealFunction univariateRealFunction0 = null;
      brentSolver0.setFunctionValueAccuracy((-1.0));
      brentSolver0.setAbsoluteAccuracy((-1391.18));
      brentSolver0.defaultFunctionValueAccuracy = (-1774.605);
      brentSolver0.functionValueAccuracy = 0.0;
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-1,391.18, initial=0, upper=0
      brentSolver0.solve((UnivariateRealFunction) null, (-1391.18), 0.0, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double double0 = 0.0;
      brentSolver0.resetFunctionValueAccuracy();
      double double1 = 1671.4327808404885;
      brentSolver0.setResult(0.0, 5024);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=1,671.433, upper=0
      brentSolver0.solve(0.0, 0.0, 1671.4327808404885);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1515()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1,312, initial=1,312, upper=1,312
      brentSolver0.solve(1312.0, 1312.0, 1312.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22618()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      brentSolver0.functionValue = 2.000001430797577;
      PolynomialFunction polynomialFunction4 = polynomialFunction2.subtract(polynomialFunction0);
      polynomialFunctionArray0[3] = polynomialFunction2;
      PolynomialFunction polynomialFunction5 = polynomialFunction2.multiply(polynomialFunction0);
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction6 = polynomialFunction0.polynomialDerivative();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-6, 470.12062, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21842()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction2.add(polynomialFunction0);
      double double0 = polynomialFunction2.value((-499.29787962399));
      double double1 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction2;
      polynomialFunctionArray0[1] = polynomialFunction2;
      brentSolver0.functionValue = (-499.29787962399);
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction4 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction2.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21731()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      brentSolver0.functionValue = 2.000001430797577;
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[3] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19533()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = polynomialFunction2.value((-499.29787962399));
      double double1 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction2;
      polynomialFunctionArray0[1] = polynomialFunction2;
      brentSolver0.functionValue = (-499.29787962399);
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction2.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19457()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      brentSolver0.functionValue = (-499.29787962399);
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18263()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction2.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      brentSolver0.functionValue = (-499.29787962399);
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction4 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction0.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12173()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      brentSolver0.functionValue = 2.000001430797577;
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17483()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction2;
      polynomialFunctionArray0[1] = polynomialFunction2;
      brentSolver0.functionValue = (-499.29787962399);
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction2.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16972()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      brentSolver0.functionValue = (-499.29787962399);
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22179()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      brentSolver0.functionValue = 2.000001430797577;
      PolynomialFunction polynomialFunction4 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction0.subtract(polynomialFunction2);
      PolynomialFunction polynomialFunction7 = polynomialFunction1.add(polynomialFunction2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-6, 470.12062, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21900()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      brentSolver0.functionValue = 2.000001430797577;
      polynomialFunctionArray0[3] = polynomialFunction2;
      PolynomialFunction polynomialFunction4 = polynomialFunction2.multiply(polynomialFunction0);
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction5 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction7 = polynomialFunction1.add(polynomialFunction2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-6, 470.12062, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21632()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      brentSolver0.functionValue = 2.000001430797577;
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction6 = polynomialFunction1.add(polynomialFunction2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-6, 470.12062, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19919()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      brentSolver0.functionValue = 2.000001430797577;
      polynomialFunctionArray0[3] = polynomialFunction2;
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.add(polynomialFunction3);
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction5 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction7 = polynomialFunction1.add(polynomialFunction2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-6, 470.12062, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17987()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      brentSolver0.functionValue = 2.000001430797577;
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction4 = polynomialFunction2.subtract(polynomialFunction3);
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction5 = polynomialFunction2.polynomialDerivative();
      double double1 = polynomialFunction2.value(105.6);
      PolynomialFunction polynomialFunction6 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction7 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction8 = polynomialFunction1.add(polynomialFunction2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-6, 470.12062, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14779()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      brentSolver0.functionValue = 2.000001430797577;
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction1.add(polynomialFunction2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-6, 470.12062, 1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22102()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.clearResult();
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-328.24977891);
      brentSolver0.resetFunctionValueAccuracy();
      double double0 = 0.0;
      doubleArray0[1] = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.polynomialDerivative();
      double double1 = brentSolver0.solve_original(polynomialFunction0, (-5.458755973084584E-10), 14.0024, 0.0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-328.25, initial=9.335, upper=-1
      brentSolver0.solve((-328.24977891), (-1.0), 9.334933276927947);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20840()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 1983.62;
      doubleArray0[1] = (-824.9167747);
      double double0 = 1.0E-14;
      doubleArray0[2] = 1.0E-14;
      double double1 = (-1870.3125808479324);
      doubleArray0[3] = (-1870.3125808479324);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction1);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double2 = brentSolver0.solve_original(polynomialFunction0, (-1870.3125808479324), 1.0E-14, (-824.9167747));
      double double3 = 2369.737909727204;
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=2,369.738, initial=4,503.735, upper=0
      brentSolver0.solve(2369.737909727204, 1.0E-14, 4503.735);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20404()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = 441.439546525061;
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 2.8615869650155006E-6;
      doubleArray1[1] = 0.0;
      doubleArray1[2] = 2.0000028615951537;
      doubleArray1[3] = (-4.501565305353689E-12);
      doubleArray1[4] = 2.8615869650155006E-6;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray1);
      BrentSolver brentSolver0 = new BrentSolver();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1);
      brentSolver0.resetFunctionValueAccuracy();
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction4 = polynomialFunction3.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = (PolynomialFunction)polynomialFunction3.derivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction0.subtract(polynomialFunction5);
      String string0 = polynomialFunction3.toString();
      double double0 = brentSolver0.solve_original(polynomialFunction3, (-1255.034109219), 1.0E-15, 0.0);
      brentSolver0.setRelativeAccuracy(2.0000028615951537);
      PolynomialFunction polynomialFunction7 = polynomialFunction4.polynomialDerivative();
      PolynomialFunction polynomialFunction8 = polynomialFunction0.polynomialDerivative();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      brentSolver0.solve(1.0E-15, 2500.0, 5.00000000069889E-7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20051()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 1983.62;
      doubleArray0[1] = (-824.9167747);
      doubleArray0[2] = 1.0E-14;
      doubleArray0[3] = (-1870.3125808479324);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction1);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve_original(polynomialFunction0, (-1870.3125808479324), 1.0E-14, (-824.9167747));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=4,503.735, initial=-686.4, upper=-0
      brentSolver0.solve(4503.735, (-1.528492908062544E-9), (-686.4));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20038()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 1983.62;
      doubleArray0[1] = (-824.9167747);
      doubleArray0[2] = 1.0E-14;
      doubleArray0[3] = (-1870.3125808479324);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction1);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve_original(polynomialFunction0, (-1870.3125808479324), 1.0E-14, (-824.9167747));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=2,628.623, initial=1,008.732, upper=1,983.62
      brentSolver0.solve(2628.623087, 1983.62, 1008.732);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19117()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = 441.439546525061;
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 2.8615869650155006E-6;
      doubleArray1[1] = 0.0;
      doubleArray1[2] = 2.0000028615951537;
      doubleArray1[3] = (-4.501565305353689E-12);
      doubleArray1[4] = 2.8615869650155006E-6;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray1);
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.resetFunctionValueAccuracy();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.polynomialDerivative();
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction1.derivative();
      String string0 = polynomialFunction1.toString();
      double double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0);
      PolynomialFunction polynomialFunction3 = polynomialFunction2.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      brentSolver0.solve(1.0E-15, 2500.0, 5.00000000069889E-7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22083()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (-491.9069243827798);
      doubleArray0[1] = (-316.636);
      doubleArray0[2] = 1.0;
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[2];
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      polynomialFunctionArray0[0] = polynomialFunction0;
      double[] doubleArray1 = new double[6];
      doubleArray1[0] = 1.0;
      doubleArray1[1] = (-316.636);
      doubleArray1[2] = (-316.636);
      doubleArray1[3] = 1.0;
      doubleArray1[4] = (-491.9069243827798);
      doubleArray1[5] = (-316.636);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      polynomialFunctionArray0[1] = polynomialFunction1;
      PolynomialSplineFunction polynomialSplineFunction0 = new PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0);
      PolynomialSplineFunction polynomialSplineFunction1 = polynomialSplineFunction0.polynomialSplineDerivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialSplineFunction1);
      // Declared exception: org.apache.commons.math.ArgumentOutsideDomainException
      // Argument 5,320.637 outside domain [-491.907 ; 1]
      brentSolver0.solve((-316.636), 5320.63728, (-14.676662723783558));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21922()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (-491.9069243827798);
      doubleArray0[1] = (-316.636);
      doubleArray0[2] = 1.0;
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[2];
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      polynomialFunctionArray0[0] = polynomialFunction0;
      double[] doubleArray1 = new double[6];
      doubleArray1[0] = 1.0;
      doubleArray1[1] = (-316.636);
      doubleArray1[2] = (-491.9069243827798);
      doubleArray1[3] = 1.0;
      doubleArray1[4] = (-491.9069243827798);
      doubleArray1[5] = (-316.636);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      polynomialFunctionArray0[1] = polynomialFunction1;
      PolynomialSplineFunction polynomialSplineFunction0 = new PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0);
      PolynomialSplineFunction polynomialSplineFunction1 = polynomialSplineFunction0.polynomialSplineDerivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialSplineFunction1);
      // Declared exception: org.apache.commons.math.ArgumentOutsideDomainException
      // Argument 5,320.637 outside domain [-491.907 ; 1]
      brentSolver0.solve((-316.636), 5320.63728, 1.0E-14);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20575()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (-491.9069243827798);
      doubleArray0[1] = (-316.636);
      doubleArray0[2] = 1.0;
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[2];
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      polynomialFunctionArray0[0] = polynomialFunction0;
      double[] doubleArray1 = new double[6];
      doubleArray1[0] = 1.0;
      doubleArray1[1] = (-316.636);
      doubleArray1[2] = (-316.636);
      doubleArray1[3] = 1.0;
      doubleArray1[4] = (-491.9069243827798);
      doubleArray1[5] = (-316.636);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      polynomialFunctionArray0[1] = polynomialFunction1;
      PolynomialSplineFunction polynomialSplineFunction0 = new PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.add(polynomialFunction1);
      PolynomialSplineFunction polynomialSplineFunction1 = polynomialSplineFunction0.polynomialSplineDerivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialSplineFunction1);
      double double0 = 1.0E-14;
      // Declared exception: org.apache.commons.math.ArgumentOutsideDomainException
      // Argument 5,320.637 outside domain [-491.907 ; 1]
      brentSolver0.solve((-316.636), 5320.63728, 1.0E-14);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9792()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (-491.9069243827798);
      doubleArray0[1] = (-316.636);
      doubleArray0[2] = 1.0;
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[2];
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      polynomialFunctionArray0[0] = polynomialFunction0;
      double[] doubleArray1 = new double[6];
      doubleArray1[0] = 1.0;
      doubleArray1[1] = (-316.636);
      doubleArray1[2] = (-316.636);
      doubleArray1[3] = 1.0;
      doubleArray1[4] = (-491.9069243827798);
      doubleArray1[5] = (-316.636);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      polynomialFunctionArray0[1] = polynomialFunction1;
      PolynomialSplineFunction polynomialSplineFunction0 = new PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0);
      PolynomialSplineFunction polynomialSplineFunction1 = polynomialSplineFunction0.polynomialSplineDerivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialSplineFunction1);
      // Declared exception: org.apache.commons.math.ArgumentOutsideDomainException
      // Argument 5,320.637 outside domain [-491.907 ; 1]
      brentSolver0.solve((-316.636), 5320.63728, 1.0E-14);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21970()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 2.8615869650155006E-6;
      doubleArray1[1] = 0.0;
      doubleArray1[2] = 2.0000028615951537;
      doubleArray1[3] = (-4.501565305353689E-12);
      doubleArray1[4] = 105.68281503891971;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray1);
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.resetFunctionValueAccuracy();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.polynomialDerivative();
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction1.derivative();
      double double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray1, doubleArray1);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunctionLagrangeForm0, (-2707.1), 2.8615869650155006E-6, 5.00000000069889E-7);
      BrentSolver brentSolver1 = new BrentSolver();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-2,707.1, initial=0, upper=-0
      brentSolver1.solve((-2707.1), (-4.501565305353689E-12), 2.2892761230686176E-5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17787()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 2.8615869650155006E-6;
      doubleArray1[1] = 0.0;
      doubleArray1[2] = 2.0000028615951537;
      doubleArray1[3] = (-4.501565305353689E-12);
      doubleArray1[4] = (-1.0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray1);
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.resetFunctionValueAccuracy();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.polynomialDerivative();
      brentSolver0.functionValueAccuracy = 2.0000028615951537;
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction1.derivative();
      double double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray1, doubleArray1);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunctionLagrangeForm0, (-2707.1), 2.8615869650155006E-6, 5.00000000069889E-7);
      BrentSolver brentSolver1 = new BrentSolver();
      double double2 = brentSolver1.solve(univariateRealFunction0, 1.5679072816348976E-5, 6020.600042709376, 562.6130329736707);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-2,707.1, initial=0, upper=-0
      brentSolver1.solve((-2707.1), (-4.501565305353689E-12), 2.2892761230686176E-5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10663()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 2.8615869650155006E-6;
      doubleArray1[1] = 0.0;
      doubleArray1[2] = 2.0000028615951537;
      doubleArray1[3] = (-4.501565305353689E-12);
      doubleArray1[4] = (-1.0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray1);
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.resetFunctionValueAccuracy();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      double double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray1, doubleArray1);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunctionLagrangeForm0, (-2707.1), 2.8615869650155006E-6, 0.0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=1, upper=0
      brentSolver0.solve(2.8615869650155006E-6, 0.0, 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21547()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-3600.711347), 1.0E-14, (-2058.06222));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17023()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(441.439546525061, 1825.2543042142743, 1809.893391851107);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16732()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 1.0E-14, 441.439546525061, 0.4375749999999998);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20096()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction2.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      PolynomialFunction polynomialFunction4 = polynomialFunction1.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction4.polynomialDerivative();
      PolynomialFunction polynomialFunction6 = polynomialFunction0.add(polynomialFunction5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-499.29787962399), 441.439546525061, 56.2806517439308);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16360()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[2] = 441.439546525061;
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 2.8615869650155006E-6;
      doubleArray1[1] = 0.0;
      doubleArray1[2] = 2.0000028615951537;
      doubleArray1[3] = (-4.501565305353689E-12);
      doubleArray1[4] = (-1.0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray1);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-1207.356729474844), 441.439546525061, (-767.289845208541));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11628()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      brentSolver0.functionValue = 2.000001430797577;
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      brentSolver0.resultComputed = true;
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-848.108, initial=2, upper=0
      brentSolver0.solve((-848.10840965), 0.0, 2.000001430797577);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11423()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      BrentSolver brentSolver1 = new BrentSolver();
      brentSolver1.resetFunctionValueAccuracy();
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-2249.984584383762);
      doubleArray0[1] = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      brentSolver0.setAbsoluteAccuracy((-1538.68755913));
      double double0 = 1.4999990000000036;
      double double1 = brentSolver1.solve_original(polynomialFunction0, 0.0, 1.4999990000000036, 5.956460842655763E-6);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      double double2 = (-2707.1);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=-1,612.653, upper=-1,255.034
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 0.0, (-1255.034109219), (-1612.6530520862498));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4676()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      doubleArray0[0] = (-2.156271594970473E-9);
      doubleArray0[1] = (-397.0);
      doubleArray0[2] = 251.0;
      doubleArray0[3] = 0.0;
      doubleArray0[4] = (-2090.593855786886);
      doubleArray0[5] = (-1305.7887);
      doubleArray0[6] = (-2.9294871867009204E-12);
      doubleArray0[7] = (-2024.5253545);
      doubleArray0[8] = (-138.31);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = (-2090.593855786886);
      doubleArray1[1] = (-138.31);
      doubleArray1[2] = (-138.31);
      doubleArray1[3] = (-2.9294871867009204E-12);
      doubleArray1[4] = (-138.31);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      double double0 = polynomialFunction1.value((-1305.7887));
      PolynomialFunction polynomialFunction2 = polynomialFunction1.add(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction2.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.subtract(polynomialFunction1);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-2024.5253545), 0.0, (-2.9294871867009204E-12));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4078()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      double[] doubleArray1 = new double[5];
      doubleArray1[0] = 2.8615869650155006E-6;
      doubleArray1[1] = 0.0;
      doubleArray1[2] = 2.0000028615951537;
      doubleArray1[3] = (-4.501565305353689E-12);
      doubleArray1[4] = (-1.0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray1);
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.resetFunctionValueAccuracy();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      double double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray1, doubleArray1);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunctionLagrangeForm0, (-2707.1), 2.8615869650155006E-6, 5.00000000069889E-7);
      BrentSolver brentSolver1 = new BrentSolver();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-2,707.1, initial=0, upper=-0
      brentSolver1.solve((-2707.1), (-4.501565305353689E-12), 2.2892761230686176E-5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4050()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 1.0E-14, 441.439546525061, 2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2646()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = polynomialFunction0.value((-857.3333649));
      double double1 = (-3654.8694772);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-3,654.869, initial=441.44, upper=-3,654.869
      brentSolver0.solve((-3654.8694772), (-3654.8694772), 441.439546525061);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1573()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.subtract(polynomialFunction2);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.add(polynomialFunction0);
      double double0 = (-2301.70606283283);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=2,125.442, initial=-2,730.651, upper=3,057.675
      brentSolver0.solve(2125.442, 3057.6753614955273, (-2730.65089410048));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1286()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.resetFunctionValueAccuracy();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      double double0 = brentSolver0.solve_original(polynomialFunction0, 0.0, 14.0024, 2.0);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 0.0, 5.00000000069889E-7, 1.0E-14);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-0, initial=1,051.148, upper=0.5
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-5.458755973084584E-10), 0.5, 1051.1477828133459);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1193()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = brentSolver0.solve((-2301.70606283283), 0.0, (-499.29787962399));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-499.298, initial=441.44, upper=0
      brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-499.29787962399), 0.0, 441.439546525061);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test980()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-328.24977891);
      brentSolver0.resetFunctionValueAccuracy();
      double double0 = 0.0;
      doubleArray0[1] = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      double double1 = brentSolver0.solve_original(polynomialFunction0, (-5.458755973084584E-10), 14.0024, 0.0);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-328.25, initial=-328.25, upper=0
      brentSolver0.solve((UnivariateRealFunction) polynomialFunctionLagrangeForm0, (-328.24977891), 0.0, (-328.24977891));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test872()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction1);
      brentSolver1.resetRelativeAccuracy();
      PolynomialFunction polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1);
      PolynomialFunction polynomialFunction3 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction3.add(polynomialFunction1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver1.solve((-848.10840965), 477.81425777, 4.071961697405058E-6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test858()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction1.derivative();
      brentSolver0.resetRelativeAccuracy();
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction5 = polynomialFunction2.add(polynomialFunction3);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=441.44, initial=2, upper=1,095.061
      brentSolver0.solve(441.439546525061, 1095.061120643481, 2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test843()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction1.derivative();
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction0;
      polynomialFunctionArray0[2] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction0;
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=441.44, initial=136.59, upper=441.44
      brentSolver0.solve(441.439546525061, 441.439546525061, 136.59);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test97()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-328.24977891);
      brentSolver0.resetFunctionValueAccuracy();
      double double0 = 0.0;
      doubleArray0[1] = 0.0;
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      double double1 = (-1811.6709168471);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-328.25, initial=-328.25, upper=-1,811.671
      brentSolver0.solve((UnivariateRealFunction) polynomialFunctionLagrangeForm0, (-328.24977891), (-1811.6709168471), (-328.24977891));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9263()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(441.439546525061, 1834.8766, 1809.893391851107);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1);
      double double0 = polynomialFunction0.value((-2179.271));
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = polynomialFunction1.add(polynomialFunction0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5144()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1.088, initial=1.088, upper=1.088
      brentSolver0.solve(1.0876371931, 1.0876371931, 1.0876371931);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27803()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      UnivariateRealFunction univariateRealFunction1 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(univariateRealFunction1);
      brentSolver0.functionValueAccuracy = 1.9241660255661967E-6;
      brentSolver0.setAbsoluteAccuracy((-1.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25860()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = (PolynomialFunction)polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction1);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.negate();
      brentSolver0.functionValueAccuracy = 1.9241660255661967E-6;
      brentSolver0.setAbsoluteAccuracy((-1.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24639()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(univariateRealFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      brentSolver0.functionValueAccuracy = 1.9241660255661967E-6;
      brentSolver0.setAbsoluteAccuracy((-1.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23118()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = (PolynomialFunction)polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction1);
      String string0 = polynomialFunction1.toString();
      brentSolver0.functionValueAccuracy = 1.9241660255661967E-6;
      brentSolver0.setAbsoluteAccuracy((-1.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21609()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(univariateRealFunction0);
      brentSolver0.functionValueAccuracy = 1.9241660255661967E-6;
      brentSolver0.setAbsoluteAccuracy((-1.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25487()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = (PolynomialFunction)polynomialFunction0.derivative();
      PolynomialFunction polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      brentSolver0.setAbsoluteAccuracy(441.439546525061);
      String string0 = polynomialFunction0.toString();
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-3115.246896380987), 443.606, 0.0);
      double double1 = brentSolver0.solve((-3115.246896380987), 0.0, (-8.82879093050122E-4));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      brentSolver0.solve((-8.82879093050122E-4), 441.439546525061, 198.28482943);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}