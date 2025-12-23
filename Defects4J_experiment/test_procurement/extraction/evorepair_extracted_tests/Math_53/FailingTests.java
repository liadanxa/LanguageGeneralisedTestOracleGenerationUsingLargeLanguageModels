// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.util.List;
import org.apache.commons.math.complex.Complex;
import org.apache.commons.math.complex.ComplexField;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test10410()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ZERO.asin();
      Complex complex2 = Complex.NaN;
      Complex complex3 = Complex.ONE;
      Complex complex4 = complex3.sin();
      Complex complex5 = complex1.asin();
      Complex complex6 = complex4.add(complex0);
      Complex complex7 = Complex.I;
      int int0 = complex7.hashCode();
      Complex complex8 = complex7.conjugate();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex6.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9718()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ZERO.asin();
      Complex complex2 = complex1.ZERO.asin();
      Complex complex3 = complex0.sqrt1z();
      Complex complex4 = complex2.INF.tanh();
      boolean boolean0 = complex3.isNaN();
      Complex complex5 = complex3.I.divide(complex2);
      ComplexField complexField0 = complex0.NaN.getField();
      Complex complex6 = complex1.sqrt1z();
      Complex complex7 = complex0.asin();
      boolean boolean1 = complex2.isNaN();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8954()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ZERO.asin();
      Complex complex2 = complex1.ZERO.asin();
      Complex complex3 = complex0.sqrt1z();
      boolean boolean0 = complex3.isNaN();
      ComplexField complexField0 = complex0.NaN.getField();
      Complex complex4 = complex1.sqrt1z();
      Complex complex5 = complex0.asin();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex3.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10556()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.sqrt1z();
      Complex complex2 = Complex.I;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8660()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ZERO.asin();
      Complex complex2 = complex0.sqrt1z();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5787()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ZERO.asin();
      Complex complex2 = Complex.NaN;
      Complex complex3 = complex0.sqrt1z();
      boolean boolean0 = complex3.isNaN();
      Complex complex4 = complex0.asin();
      Complex complex5 = complex2.add_original(complex3);
      Complex complex6 = Complex.INF;
      Complex complex7 = complex6.multiply(complex5);
      double double0 = complex6.ZERO.getArgument();
      Complex complex8 = complex0.acos();
      Complex complex9 = complex6.subtract(complex2);
      Object object0 = complex5.readResolve();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex3.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6192()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = Complex.ZERO;
      Complex complex2 = Complex.NaN;
      boolean boolean0 = complex2.isInfinite();
      Complex complex3 = complex0.atan();
      Complex complex4 = complex0.log();
      Complex complex5 = complex3.sinh();
      Complex complex6 = Complex.ONE;
      double double0 = complex6.getArgument();
      double double1 = complex5.getArgument();
      Complex complex7 = complex3.exp();
      Complex complex8 = Complex.INF;
      Complex complex9 = new Complex(0.8813735870195429, Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex9.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1293()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ZERO.asin();
      Complex complex2 = complex1.ZERO.asin();
      Complex complex3 = complex0.sqrt1z();
      boolean boolean0 = complex3.isNaN();
      ComplexField complexField0 = complex0.NaN.getField();
      Complex complex4 = complex0.ZERO.negate();
      ComplexField complexField1 = complex0.getField();
      Complex complex5 = complex0.add(complex3);
      Complex complex6 = Complex.INF;
      Complex complex7 = complex6.pow(complex0);
      Complex complex8 = complex3.divide(complex6);
      double double0 = complex8.getImaginary();
      Complex complex9 = complex0.INF.negate();
      Object object0 = complex4.readResolve();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex3.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test781()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.sqrt1z();
      Complex complex2 = complex0.divide(complex1);
      Complex complex3 = complex2.ZERO.exp();
      Complex complex4 = complex0.multiply(complex1);
      Complex complex5 = complex4.sqrt();
      Object object0 = complex0.readResolve();
      Complex complex6 = Complex.ZERO;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test88()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.sqrt1z();
      Complex complex2 = complex0.multiply(complex1);
      Complex complex3 = complex2.sqrt();
      Object object0 = complex0.readResolve();
      Complex complex4 = Complex.ZERO;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test82()  throws Throwable  {
    try {
      Complex complex0 = new Complex(1843.519835, 1843.519835);
      Complex complex1 = complex0.tan();
      Complex complex2 = complex1.sinh();
      Complex complex3 = complex0.createComplex(1843.519835, 1843.519835);
      Complex complex4 = complex3.acos();
      Complex complex5 = complex4.ZERO.pow(complex3);
      Complex complex6 = complex5.INF.tan();
      int int0 = complex5.ZERO.hashCode();
      Complex complex7 = complex4.INF.negate();
      Complex complex8 = complex7.I.cos();
      Complex complex9 = complex8.ZERO.conjugate();
      Complex complex10 = complex4.ONE.asin();
      Object object0 = complex4.INF.readResolve();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex4.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8997()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.acos();
      Complex complex2 = complex1.multiply(complex0);
      Complex complex3 = complex0.ZERO.multiply(1.176342548272881E-8);
      boolean boolean0 = complex0.isInfinite();
      Complex complex4 = complex0.atan();
      int int0 = complex4.ONE.hashCode();
      Complex complex5 = complex2.negate();
      Complex complex6 = Complex.NaN;
      Complex complex7 = complex6.sin();
      double double0 = complex6.abs();
      Complex complex8 = complex5.conjugate();
      String string0 = complex2.toString();
      Complex complex9 = complex7.sinh();
      Complex complex10 = complex3.tan();
      Complex complex11 = complex0.cosh();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex9.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8657()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.acos();
      Complex complex2 = complex1.multiply(complex0);
      Complex complex3 = complex0.ZERO.multiply(1.176342548272881E-8);
      boolean boolean0 = complex0.isInfinite();
      Complex complex4 = complex0.atan();
      int int0 = complex4.ONE.hashCode();
      Complex complex5 = Complex.INF;
      Complex complex6 = complex3.negate();
      Complex complex7 = complex5.INF.log();
      ComplexField complexField0 = complex4.getField();
      Complex complex8 = complex4.NaN.divide(complex3);
      Complex complex9 = complex8.INF.asin();
      Complex complex10 = complex6.asin();
      Complex complex11 = complex10.INF.multiply(complex5);
      Complex complex12 = complex0.tan();
      Complex complex13 = complex12.ONE.negate();
      Complex complex14 = complex0.conjugate();
      Complex complex15 = complex1.conjugate();
      Complex complex16 = complex3.sin();
      Complex complex17 = complex11.conjugate();
      Complex complex18 = complex2.add_original(complex5);
      Complex complex19 = complex13.cos();
      Complex complex20 = complex4.asin();
      Complex complex21 = complex14.tanh();
      Complex complex22 = complex19.conjugate();
      Complex complex23 = Complex.ZERO;
      Complex complex24 = Complex.INF;
      Complex complex25 = complex24.divide(complex2);
      Complex complex26 = complex18.tan();
      double double0 = complex8.getImaginary();
      Complex complex27 = new Complex((-424.0), Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex27.add(complex16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8320()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.acos();
      Complex complex2 = complex1.multiply(complex0);
      Complex complex3 = complex0.ZERO.multiply(1.176342548272881E-8);
      boolean boolean0 = complex0.isInfinite();
      Complex complex4 = complex0.atan();
      int int0 = complex4.ONE.hashCode();
      Complex complex5 = complex4.I.tan();
      Complex complex6 = complex5.INF.log();
      ComplexField complexField0 = complex4.getField();
      Complex complex7 = complex4.NaN.divide(complex3);
      Complex complex8 = complex7.INF.asin();
      Complex complex9 = complex5.asin();
      Complex complex10 = complex9.INF.multiply(complex5);
      Complex complex11 = complex0.tan();
      Complex complex12 = complex11.ONE.negate();
      Complex complex13 = complex0.conjugate();
      Complex complex14 = complex13.ONE.sin();
      Complex complex15 = complex13.NaN.conjugate();
      Complex complex16 = complex15.INF.add_original(complex9);
      Complex complex17 = complex14.cos();
      Complex complex18 = complex11.ZERO.asin();
      Complex complex19 = complex14.tanh();
      Complex complex20 = complex2.conjugate();
      Complex complex21 = Complex.NaN;
      Complex complex22 = complex0.divide(complex3);
      Complex complex23 = complex21.tan();
      double double0 = complex11.getImaginary();
      Complex complex24 = new Complex(Double.NaN, 857.794112);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex24.add(complex0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8274()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.acos();
      Complex complex2 = complex1.multiply(complex0);
      Complex complex3 = complex0.ZERO.multiply(1.176342548272881E-8);
      boolean boolean0 = complex0.isInfinite();
      Complex complex4 = complex0.atan();
      int int0 = complex4.ONE.hashCode();
      Complex complex5 = complex4.I.tan();
      Complex complex6 = complex3.negate();
      Complex complex7 = complex5.INF.log();
      ComplexField complexField0 = complex4.getField();
      Complex complex8 = complex4.NaN.divide(complex3);
      Complex complex9 = complex8.INF.asin();
      Complex complex10 = complex6.asin();
      Complex complex11 = complex10.INF.multiply(complex5);
      Complex complex12 = complex0.tan();
      Complex complex13 = complex12.ONE.negate();
      Complex complex14 = complex0.conjugate();
      Complex complex15 = complex1.conjugate();
      Complex complex16 = complex3.sin();
      Complex complex17 = complex11.conjugate();
      Complex complex18 = complex2.add_original(complex5);
      Complex complex19 = complex13.cos();
      Complex complex20 = complex4.asin();
      Complex complex21 = complex14.tanh();
      Complex complex22 = complex19.conjugate();
      Complex complex23 = Complex.NaN;
      Complex complex24 = Complex.INF;
      Complex complex25 = complex24.divide(complex2);
      Complex complex26 = complex18.tan();
      double double0 = complex8.getImaginary();
      Complex complex27 = new Complex((-424.0), Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex27.add(complex16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7780()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.acos();
      Complex complex2 = complex1.multiply(complex0);
      Complex complex3 = complex0.ZERO.multiply(1.176342548272881E-8);
      boolean boolean0 = complex0.isInfinite();
      Complex complex4 = complex0.atan();
      int int0 = complex4.ONE.hashCode();
      Complex complex5 = complex4.I.tan();
      Complex complex6 = Complex.ONE;
      Complex complex7 = complex5.INF.log();
      ComplexField complexField0 = complex4.getField();
      Complex complex8 = complex4.NaN.divide(complex3);
      Complex complex9 = complex5.INF.negate();
      Complex complex10 = complex8.INF.asin();
      Complex complex11 = complex6.asin();
      Complex complex12 = complex11.INF.multiply(complex5);
      Complex complex13 = complex0.tan();
      Complex complex14 = complex13.ONE.negate();
      Complex complex15 = complex0.conjugate();
      Complex complex16 = complex15.ONE.sin();
      Complex complex17 = complex15.NaN.conjugate();
      Complex complex18 = complex17.INF.add_original(complex11);
      Complex complex19 = complex18.ZERO.pow(complex0);
      Complex complex20 = complex16.cos();
      Complex complex21 = complex13.ZERO.asin();
      Complex complex22 = complex16.tanh();
      Complex complex23 = complex2.conjugate();
      Complex complex24 = Complex.NaN;
      Complex complex25 = complex0.divide(complex6);
      Complex complex26 = complex24.tan();
      double double0 = complex13.getImaginary();
      Complex complex27 = new Complex(Double.NaN, 857.794112);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex27.add(complex0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7616()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.acos();
      Complex complex2 = complex1.multiply(complex0);
      Complex complex3 = complex0.ZERO.multiply(1.176342548272881E-8);
      boolean boolean0 = complex0.isInfinite();
      Complex complex4 = complex0.atan();
      int int0 = complex4.ONE.hashCode();
      Complex complex5 = complex4.I.tan();
      Complex complex6 = complex5.INF.log();
      ComplexField complexField0 = complex4.getField();
      Complex complex7 = complex4.NaN.divide(complex3);
      Complex complex8 = complex7.INF.asin();
      Complex complex9 = complex5.asin();
      Complex complex10 = complex9.INF.multiply(complex5);
      Complex complex11 = complex0.tan();
      Complex complex12 = complex11.ONE.negate();
      Complex complex13 = complex0.conjugate();
      Complex complex14 = complex13.ONE.sin();
      Complex complex15 = complex13.NaN.conjugate();
      Complex complex16 = complex15.INF.add_original(complex9);
      Complex complex17 = complex14.cos();
      Complex complex18 = complex11.ZERO.asin();
      Complex complex19 = complex18.INF.multiply(complex0);
      Complex complex20 = complex14.tanh();
      Complex complex21 = complex2.conjugate();
      Complex complex22 = Complex.NaN;
      Complex complex23 = complex0.divide(complex3);
      Complex complex24 = complex22.tan();
      double double0 = complex11.getImaginary();
      Complex complex25 = new Complex(Double.NaN, 857.794112);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex25.add(complex0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5408()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      String string0 = complex0.toString();
      Complex complex1 = complex0.conjugate();
      Complex complex2 = complex1.add(complex0);
      boolean boolean0 = complex1.isInfinite();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex0.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test889()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.cosh();
      Complex complex2 = complex1.I.cosh();
      Complex complex3 = complex1.subtract(complex0);
      Complex complex4 = complex3.negate();
      Complex complex5 = complex4.ZERO.log();
      Complex complex6 = complex3.sqrt1z();
      Complex complex7 = Complex.I;
      Complex complex8 = complex3.add_original(complex7);
      double double0 = complex8.INF.getArgument();
      Complex complex9 = complex4.sinh();
      Complex complex10 = complex8.add(complex0);
      Complex complex11 = complex8.add(complex2);
      Complex complex12 = complex6.I.sqrt1z();
      Complex complex13 = complex10.NaN.sqrt();
      String string0 = complex7.toString();
      Complex complex14 = complex8.NaN.tanh();
      Complex complex15 = complex1.acos();
      Complex complex16 = complex10.acos();
      Complex complex17 = complex1.subtract(complex6);
      Complex complex18 = complex2.add_original(complex8);
      int int0 = complex7.hashCode();
      Complex complex19 = complex3.NaN.asin();
      double double1 = complex7.getReal();
      Complex complex20 = complex5.cosh();
      Complex complex21 = complex12.sin();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex20.add(complex0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test625()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = Complex.I;
      Complex complex2 = complex1.I.sin();
      Complex complex3 = complex2.ONE.divide(complex1);
      Complex complex4 = complex0.add(complex1);
      Complex complex5 = complex4.ZERO.cos();
      int int0 = complex4.hashCode();
      Complex complex6 = complex4.exp();
      Complex complex7 = Complex.ONE;
      Complex complex8 = complex7.tanh();
      Complex complex9 = complex4.cos();
      Complex complex10 = complex8.subtract(complex2);
      Complex complex11 = complex7.createComplex((-542.9), (-542.9));
      int int1 = complex9.hashCode();
      Complex complex12 = complex6.atan();
      Complex complex13 = complex0.sqrt1z();
      Complex complex14 = complex2.tanh();
      Complex complex15 = complex2.conjugate();
      Complex complex16 = complex7.createComplex((-542.9), (-542.9));
      Complex complex17 = complex9.divide(complex1);
      Complex complex18 = complex11.tan();
      double double0 = complex9.getImaginary();
      Complex complex19 = new Complex(Double.NaN, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex19.add(complex3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1656()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.ZERO.asin();
      double double0 = complex0.NaN.getArgument();
      Complex complex2 = complex1.tanh();
      Complex complex3 = complex1.add(complex2);
      Complex complex4 = complex1.tanh();
      Complex complex5 = complex2.log();
      Complex complex6 = complex3.asin();
      Complex complex7 = complex1.multiply(complex5);
      Complex complex8 = complex7.conjugate();
      Complex complex9 = complex3.createComplex((-990.781653), (-990.781653));
      Complex complex10 = complex5.add_original(complex7);
      int int0 = complex9.hashCode();
      Complex complex11 = complex10.tanh();
      ComplexField complexField0 = complex11.getField();
      Complex complex12 = complex10.NaN.exp();
      Complex complex13 = complex12.INF.sqrt();
      Complex complex14 = Complex.ONE;
      Complex complex15 = complex10.divide(complex14);
      Complex complex16 = complex10.conjugate();
      Complex complex17 = complex8.asin();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex10.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3965()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      double double0 = complex0.getReal();
      double double1 = complex0.I.getArgument();
      Complex complex1 = complex0.NaN.createComplex(Double.POSITIVE_INFINITY, (-693.37));
      String string0 = complex1.toString();
      Complex complex2 = Complex.ZERO;
      int int0 = complex2.hashCode();
      Complex complex3 = complex0.add(complex2);
      int int1 = complex2.NaN.hashCode();
      Complex complex4 = complex0.conjugate();
      Complex complex5 = complex3.I.cos();
      Complex complex6 = complex3.atan();
      ComplexField complexField0 = complex6.getField();
      double double2 = complex4.getImaginary();
      double double3 = complex2.INF.abs();
      Complex complex7 = Complex.I;
      Complex complex8 = complex3.sqrt1z();
      Complex complex9 = complex4.INF.subtract(complex6);
      double double4 = complex9.I.abs();
      Complex complex10 = complex9.INF.multiply(complex1);
      Complex complex11 = complex1.acos();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3539()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      double double0 = complex0.getReal();
      Complex complex1 = complex0.NaN.createComplex(Double.POSITIVE_INFINITY, (-693.37));
      String string0 = complex1.toString();
      Complex complex2 = Complex.ZERO;
      int int0 = complex2.hashCode();
      Complex complex3 = complex0.add(complex2);
      int int1 = complex2.NaN.hashCode();
      Complex complex4 = complex0.conjugate();
      Complex complex5 = complex3.atan();
      ComplexField complexField0 = complex5.getField();
      double double1 = complex4.getImaginary();
      double double2 = complex2.INF.abs();
      Complex complex6 = complex3.cos();
      Complex complex7 = complex3.sqrt1z();
      Complex complex8 = complex4.INF.subtract(complex5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex7.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      double double0 = complex0.getReal();
      double double1 = complex0.I.getArgument();
      Complex complex1 = complex0.NaN.createComplex(Double.POSITIVE_INFINITY, (-693.37));
      String string0 = complex1.toString();
      Complex complex2 = Complex.ZERO;
      int int0 = complex2.hashCode();
      Complex complex3 = complex0.add(complex2);
      int int1 = complex2.NaN.hashCode();
      Complex complex4 = complex0.conjugate();
      Complex complex5 = complex3.I.cos();
      Complex complex6 = complex3.atan();
      ComplexField complexField0 = complex6.getField();
      double double2 = complex4.getImaginary();
      double double3 = complex2.INF.abs();
      Complex complex7 = complex3.cos();
      Complex complex8 = complex3.sqrt1z();
      Complex complex9 = complex4.INF.subtract(complex6);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3427()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.ZERO.acos();
      int int0 = complex1.I.hashCode();
      Complex complex2 = complex0.asin();
      Complex complex3 = complex1.ZERO.pow(complex0);
      double double0 = complex0.ONE.abs();
      Complex complex4 = complex3.ZERO.divide(complex1);
      double double1 = complex0.NaN.abs();
      Complex complex5 = Complex.I;
      double double2 = complex2.getReal();
      Complex complex6 = Complex.ZERO;
      ComplexField complexField0 = complex5.getField();
      boolean boolean0 = complex0.isNaN();
      Complex complex7 = Complex.ZERO;
      Complex complex8 = Complex.ONE;
      Complex complex9 = complex8.sqrt1z();
      Complex complex10 = complex2.add_original(complex0);
      Complex complex11 = complex10.cosh();
      Complex complex12 = Complex.NaN;
      Complex complex13 = complex12.sin();
      Complex complex14 = complex1.negate();
      Complex complex15 = new Complex((-731.7966), 0.0);
      Complex complex16 = complex15.sinh();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex15.add(complex16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1953()  throws Throwable  {
    try {
      Complex complex0 = new Complex((-1620.495224138938), 1705.0109256814);
      Object object0 = complex0.readResolve();
      double double0 = complex0.getReal();
      Complex complex1 = complex0.tan();
      Complex complex2 = complex1.INF.tan();
      Complex complex3 = Complex.ONE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex3.I.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3402()  throws Throwable  {
    try {
      Complex complex0 = new Complex((-5775.66579), (-5775.66579));
      Complex complex1 = Complex.NaN;
      Complex complex2 = complex0.pow(complex1);
      Complex complex3 = complex0.ZERO.sinh();
      Complex complex4 = complex1.I.asin();
      Complex complex5 = complex4.ONE.add_original(complex0);
      Object object0 = complex0.ZERO.readResolve();
      Complex complex6 = complex0.tanh();
      Complex complex7 = complex1.log();
      Complex complex8 = new Complex((-5775.66579), (-5775.66579));
      Complex complex9 = complex8.cosh();
      Complex complex10 = Complex.ONE;
      Complex complex11 = complex10.pow(complex9);
      Complex complex12 = complex9.conjugate();
      Complex complex13 = Complex.ZERO;
      boolean boolean0 = complex13.equals(complex0);
      String string0 = complex4.toString();
      double double0 = complex8.getReal();
      Complex complex14 = Complex.INF;
      Complex complex15 = complex14.add_original(complex0);
      Complex complex16 = complex8.exp();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex6.add(complex9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1518()  throws Throwable  {
    try {
      Complex complex0 = new Complex((-1620.495224138938), 1705.0109256814);
      Object object0 = complex0.readResolve();
      double double0 = complex0.getReal();
      Complex complex1 = complex0.tan();
      Complex complex2 = complex1.INF.tan();
      Complex complex3 = complex1.subtract(complex0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex3.I.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5132()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      String string0 = complex0.toString();
      Complex complex1 = complex0.acos();
      Complex complex2 = complex1.ZERO.add_original(complex0);
      boolean boolean0 = complex0.isNaN();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex1.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4872()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.sqrt();
      Complex complex2 = complex0.acos();
      Complex complex3 = complex1.ZERO.sqrt1z();
      Complex complex4 = complex0.asin();
      Object object0 = complex4.NaN.readResolve();
      Complex complex5 = complex0.add_original(complex4);
      Complex complex6 = complex5.NaN.atan();
      Complex complex7 = complex0.NaN.pow(complex1);
      Complex complex8 = Complex.I;
      Complex complex9 = complex8.negate();
      double double0 = complex2.getImaginary();
      double double1 = complex0.getArgument();
      Complex complex10 = complex9.sin();
      Complex complex11 = complex9.ZERO.multiply(0.7853981633974483);
      Complex complex12 = complex7.sinh();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex10.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4759()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.sqrt();
      Complex complex2 = complex0.acos();
      Complex complex3 = complex1.ZERO.sqrt1z();
      Complex complex4 = complex0.asin();
      Complex complex5 = complex0.add_original(complex4);
      Complex complex6 = complex5.NaN.atan();
      Complex complex7 = Complex.I;
      Complex complex8 = complex3.negate();
      double double0 = complex2.getImaginary();
      Complex complex9 = complex8.sin();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex9.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2899()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.sqrt();
      String string0 = complex0.toString();
      String string1 = complex0.NaN.toString();
      Complex complex2 = complex1.acos();
      double double0 = complex2.NaN.getArgument();
      Complex complex3 = Complex.ONE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex3.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5288()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.sqrt();
      Complex complex2 = complex0.I.negate();
      ComplexField complexField0 = complex1.INF.getField();
      Complex complex3 = Complex.I;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3816()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.sqrt();
      Complex complex2 = complex0.acos();
      Complex complex3 = complex1.ZERO.sqrt1z();
      Complex complex4 = complex0.asin();
      Complex complex5 = complex0.add_original(complex4);
      Complex complex6 = complex5.NaN.atan();
      Complex complex7 = complex0.NaN.pow(complex1);
      Complex complex8 = Complex.I;
      Complex complex9 = complex4.acos();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4659()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      double double0 = complex0.getImaginary();
      Complex complex1 = Complex.INF;
      Complex complex2 = complex1.sqrt1z();
      Complex complex3 = complex0.asin();
      Object object0 = complex1.readResolve();
      Complex complex4 = new Complex(1529.076587054, (-2456.868));
      Complex complex5 = complex2.add_original(complex4);
      Complex complex6 = complex0.atan();
      Complex complex7 = new Complex((-2456.868), 0.9999999999999998);
      Complex complex8 = complex3.pow(complex7);
      Complex complex9 = Complex.I;
      Complex complex10 = complex6.negate();
      double double1 = complex8.getImaginary();
      double double2 = complex3.getArgument();
      Complex complex11 = complex8.sin();
      Complex complex12 = complex10.multiply(0.0);
      Complex complex13 = complex12.sinh();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex11.add(complex5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1580()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.sqrt();
      Complex complex2 = complex0.acos();
      Complex complex3 = complex1.ZERO.sqrt1z();
      Complex complex4 = complex0.asin();
      Complex complex5 = complex0.add_original(complex4);
      Complex complex6 = complex5.NaN.atan();
      Complex complex7 = complex0.NaN.pow(complex1);
      Complex complex8 = Complex.I;
      Complex complex9 = complex8.negate();
      double double0 = complex2.getImaginary();
      double double1 = complex0.getArgument();
      Complex complex10 = complex9.sin();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex10.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2884()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = new Complex(Double.NaN, 16.163783409865147);
      Complex complex2 = Complex.I;
      Complex complex3 = complex1.pow(complex2);
      Complex complex4 = Complex.NaN;
      double double0 = complex4.getArgument();
      Complex complex5 = Complex.ZERO;
      Complex complex6 = complex5.sqrt1z();
      Complex complex7 = complex4.createComplex(1.0, Double.NaN);
      Complex complex8 = complex2.sqrt();
      Complex complex9 = Complex.NaN;
      Complex complex10 = complex8.divide(complex3);
      Complex complex11 = complex0.sqrt1z();
      Complex complex12 = complex8.acos();
      Complex complex13 = Complex.NaN;
      double double1 = complex13.abs();
      Complex complex14 = complex11.NaN.conjugate();
      Complex complex15 = complex2.tanh();
      Complex complex16 = complex9.negate();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex15.add(complex11);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5261()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.asin();
      Complex complex2 = Complex.ONE;
      String string0 = complex1.toString();
      Complex complex3 = Complex.NaN;
      Complex complex4 = complex3.INF.asin();
      Complex complex5 = complex2.conjugate();
      Complex complex6 = complex5.I.tan();
      Complex complex7 = new Complex(2569.349, 2569.349);
      Complex complex8 = complex7.tanh();
      Complex complex9 = complex7.NaN.add_original(complex5);
      Complex complex10 = Complex.I;
      Complex complex11 = complex10.negate();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4536()  throws Throwable  {
    try {
      Complex complex0 = new Complex(0.0, 0.0);
      Complex complex1 = complex0.log();
      Complex complex2 = complex0.subtract(complex1);
      int int0 = complex1.hashCode();
      Complex complex3 = complex0.sqrt();
      boolean boolean0 = complex1.isNaN();
      Complex complex4 = complex1.cosh();
      Complex complex5 = complex0.log();
      Complex complex6 = complex4.sinh();
      Complex complex7 = Complex.INF;
      Complex complex8 = Complex.INF;
      Complex complex9 = complex4.subtract(complex3);
      Complex complex10 = complex3.subtract(complex7);
      Complex complex11 = complex0.acos();
      Object object0 = complex9.readResolve();
      Complex complex12 = complex0.subtract(complex10);
      Complex complex13 = complex0.sinh();
      Complex complex14 = complex6.conjugate();
      Complex complex15 = complex1.acos();
      Complex complex16 = complex3.cos();
      int int1 = complex11.hashCode();
      Complex complex17 = complex13.cosh();
      Complex complex18 = complex16.cosh();
      int int2 = object0.hashCode();
      Complex complex19 = Complex.ONE;
      boolean boolean1 = complex3.isInfinite();
      Complex complex20 = Complex.ZERO;
      Complex complex21 = complex8.cos();
      Complex complex22 = Complex.I;
      Complex complex23 = Complex.I;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex4.add(complex23);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2630()  throws Throwable  {
    try {
      Complex complex0 = new Complex((-1899.0424160443802), (-1899.0424160443802));
      Complex complex1 = complex0.sinh();
      Complex complex2 = complex0.multiply((-1899.0424160443802));
      Complex complex3 = complex2.sin();
      Complex complex4 = complex0.ZERO.log();
      Complex complex5 = complex0.ZERO.negate();
      Complex complex6 = complex5.conjugate();
      Complex complex7 = complex0.multiply(complex1);
      Complex complex8 = Complex.ZERO;
      Complex complex9 = complex5.acos();
      String string0 = complex7.toString();
      Complex complex10 = Complex.ZERO;
      Complex complex11 = complex10.exp();
      double double0 = complex0.abs();
      Complex complex12 = new Complex((-2452.364578182192), 0.0);
      boolean boolean0 = complex4.isNaN();
      Complex complex13 = Complex.ONE;
      Complex complex14 = Complex.I;
      Complex complex15 = complex14.tan();
      Complex complex16 = Complex.NaN;
      Complex complex17 = complex0.sinh();
      Complex complex18 = Complex.NaN;
      Complex complex19 = complex5.multiply(complex6);
      Complex complex20 = new Complex(0.0, (-2574.76));
      Complex complex21 = complex20.conjugate();
      Complex complex22 = complex21.ZERO.divide(complex7);
      Complex complex23 = Complex.ZERO;
      Complex complex24 = complex1.sqrt();
      String string1 = complex11.toString();
      Complex complex25 = new Complex(2685.6515402917325, (-2452.364578182192));
      int int0 = complex10.hashCode();
      Complex complex26 = complex24.conjugate();
      Complex complex27 = complex24.cos();
      Complex complex28 = complex0.tanh();
      Complex complex29 = complex0.tan();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex29.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test268()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = new Complex(Double.NaN, 1.0);
      Complex complex2 = Complex.I;
      Complex complex3 = complex1.pow(complex2);
      Complex complex4 = Complex.NaN;
      double double0 = complex4.getArgument();
      Complex complex5 = Complex.ZERO;
      Complex complex6 = complex5.sqrt1z();
      Complex complex7 = complex4.createComplex(1.0, Double.NaN);
      Complex complex8 = complex2.sqrt();
      Complex complex9 = complex2.tanh();
      Complex complex10 = Complex.NaN;
      Complex complex11 = complex10.tanh();
      Complex complex12 = complex8.divide(complex3);
      Complex complex13 = complex0.sqrt1z();
      Complex complex14 = complex8.acos();
      Complex complex15 = Complex.NaN;
      double double1 = complex15.abs();
      Complex complex16 = complex2.tanh();
      Complex complex17 = complex10.negate();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex16.add(complex13);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2714()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      ComplexField complexField0 = complex0.getField();
      Complex complex1 = complex0.atan();
      Complex complex2 = complex1.negate();
      Complex complex3 = complex1.multiply(0.0);
      Complex complex4 = complex3.negate();
      int int0 = complex4.hashCode();
      Complex complex5 = new Complex(0.0, 0.0);
      Complex complex6 = complex0.createComplex(0.0, 3332.582);
      Complex complex7 = complex3.multiply(complex1);
      Complex complex8 = new Complex(3332.582, Double.NaN);
      Complex complex9 = complex8.log();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.add(complex0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2714_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.NaN.negate();
      Complex complex2 = complex0.add_original(complex1);
      Object object0 = complex1.readResolve();
      Complex complex3 = Complex.ONE;
      Complex complex4 = complex0.conjugate();
      Complex complex5 = complex0.exp();
      ComplexField complexField0 = complex2.getField();
      Complex complex6 = complex0.sqrt();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex2.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1711()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.NaN.negate();
      Complex complex2 = complex0.add_original(complex1);
      Object object0 = complex1.readResolve();
      Object object1 = complex1.readResolve();
      Complex complex3 = complex0.conjugate();
      Complex complex4 = complex0.exp();
      ComplexField complexField0 = complex2.getField();
      Complex complex5 = complex4.INF.exp();
      Complex complex6 = complex0.sqrt();
      Complex complex7 = complex2.sqrt1z();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex2.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1533()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.NaN.negate();
      Complex complex2 = complex0.add_original(complex1);
      Object object0 = complex1.readResolve();
      Object object1 = complex1.readResolve();
      Complex complex3 = complex0.conjugate();
      Complex complex4 = complex0.exp();
      ComplexField complexField0 = complex2.getField();
      Complex complex5 = complex0.sqrt();
      Complex complex6 = complex2.sqrt1z();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex2.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4652()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.asin();
      int int0 = complex1.hashCode();
      Complex complex2 = complex0.acos();
      boolean boolean0 = complex1.isNaN();
      boolean boolean1 = complex2.isInfinite();
      Complex complex3 = complex0.sinh();
      Complex complex4 = complex3.cos();
      Complex complex5 = complex3.sqrt();
      Complex complex6 = complex5.sqrt();
      Complex complex7 = complex2.sqrt1z();
      Complex complex8 = complex3.sinh();
      double double0 = complex5.getReal();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex5.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4394()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.asin();
      int int0 = complex1.hashCode();
      Complex complex2 = complex1.acos();
      Complex complex3 = Complex.INF;
      boolean boolean0 = complex3.isNaN();
      boolean boolean1 = complex1.isInfinite();
      Complex complex4 = complex3.sqrt();
      Complex complex5 = complex0.sqrt1z();
      Complex complex6 = complex0.sinh();
      double double0 = complex2.getReal();
      Complex complex7 = Complex.ONE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex4.add(complex7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5219()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.sqrt();
      Complex complex2 = complex1.sqrt1z();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex0.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4909()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.negate();
      Complex complex2 = complex0.add_original(complex1);
      Complex complex3 = complex2.atan();
      Object object0 = complex0.readResolve();
      Object object1 = complex0.readResolve();
      Complex complex4 = complex2.conjugate();
      Complex complex5 = Complex.INF;
      ComplexField complexField0 = complex1.getField();
      Complex complex6 = complex3.sqrt();
      Complex complex7 = complex1.sqrt1z();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4061()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.sqrt();
      Complex complex2 = complex0.ONE.asin();
      double double0 = complex1.abs();
      Complex complex3 = Complex.ZERO;
      Complex complex4 = complex3.pow(complex1);
      Complex complex5 = complex0.add_original(complex3);
      Complex complex6 = complex5.negate();
      Complex complex7 = complex0.exp();
      ComplexField complexField0 = complex0.getField();
      Complex complex8 = complex0.sqrt();
      Complex complex9 = complex2.sqrt1z();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.add(complex5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14()  throws Throwable  {
    try {
      Complex complex0 = new Complex(2.0, 2.0);
      Complex complex1 = complex0.asin();
      double double0 = complex0.getArgument();
      Complex complex2 = complex0.multiply((-403.43245165));
      Complex complex3 = complex1.I.multiply(complex0);
      Complex complex4 = complex1.asin();
      Complex complex5 = complex4.pow(complex1);
      Complex complex6 = complex2.atan();
      Complex complex7 = complex6.INF.sqrt();
      Complex complex8 = complex6.log();
      Complex complex9 = complex0.sqrt1z();
      Complex complex10 = complex1.multiply(complex4);
      Object object0 = complex0.readResolve();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex1.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6236()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = Complex.ONE;
      Complex complex2 = complex0.subtract(complex1);
      Complex complex3 = complex1.multiply(Double.POSITIVE_INFINITY);
      Complex complex4 = complex2.multiply(Double.POSITIVE_INFINITY);
      Complex complex5 = Complex.INF;
      Complex complex6 = complex5.sqrt();
      Complex complex7 = complex0.subtract(complex3);
      Complex complex8 = complex2.log();
      Complex complex9 = complex6.sin();
      Complex complex10 = complex7.asin();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex6.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5309()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = Complex.ZERO;
      double double0 = complex0.abs();
      Complex complex2 = complex0.negate();
      Complex complex3 = complex1.subtract(complex0);
      Complex complex4 = complex2.cosh();
      Complex complex5 = new Complex(2732.1, 2732.1);
      Complex complex6 = complex1.INF.acos();
      Complex complex7 = complex5.exp();
      Complex complex8 = complex7.divide(complex5);
      Complex complex9 = complex5.tan();
      Complex complex10 = complex5.tan();
      Complex complex11 = Complex.INF;
      Complex complex12 = complex3.pow(complex11);
      Complex complex13 = complex11.multiply(complex1);
      Complex complex14 = Complex.NaN;
      boolean boolean0 = complex14.isInfinite();
      Object object0 = complex8.readResolve();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex2.add(complex8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6256()  throws Throwable  {
    try {
      Complex complex0 = new Complex(2465.54155, (-3096.898828678));
      Complex complex1 = complex0.tanh();
      Complex complex2 = complex1.add_original(complex0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1232()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.createComplex((-465.59), (-465.59));
      double double0 = complex0.abs();
      Complex complex2 = complex0.negate();
      Complex complex3 = complex1.subtract(complex0);
      Complex complex4 = new Complex(2732.1, 2732.1);
      Complex complex5 = complex4.exp();
      Complex complex6 = complex5.divide(complex4);
      Complex complex7 = complex4.tan();
      Complex complex8 = complex4.tan();
      Complex complex9 = Complex.INF;
      Complex complex10 = complex3.pow(complex9);
      Complex complex11 = complex9.multiply(complex1);
      Complex complex12 = Complex.NaN;
      boolean boolean0 = complex12.isInfinite();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex2.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.INF.createComplex(1353.0195595746, 1353.0195595746);
      double double0 = complex0.ZERO.abs();
      Complex complex2 = complex0.negate();
      Complex complex3 = complex2.INF.subtract(complex1);
      Complex complex4 = complex1.divide(complex0);
      Complex complex5 = complex2.ZERO.tan();
      Complex complex6 = complex4.tan();
      Complex complex7 = complex4.I.pow(complex2);
      Complex complex8 = complex0.multiply(complex1);
      Complex complex9 = complex4.ZERO.multiply(1353.0195595746);
      boolean boolean0 = complex0.isInfinite();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex6.add(complex8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6412()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.multiply(859.38041694);
      Complex complex2 = complex0.sinh();
      Complex complex3 = complex1.conjugate();
      Complex complex4 = complex3.add(complex0);
      double double0 = complex3.abs();
      Complex complex5 = complex3.acos();
      Complex complex6 = complex4.multiply((-1359.5));
      Complex complex7 = Complex.ONE;
      Complex complex8 = complex7.tanh();
      Complex complex9 = Complex.NaN;
      double double1 = complex7.abs();
      Complex complex10 = complex3.sinh();
      Complex complex11 = complex5.multiply((-4445.501801));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4947()  throws Throwable  {
    try {
      Complex complex0 = new Complex(6.283185307179586, 6.283185307179586);
      Complex complex1 = new Complex(-0.0, 0.0);
      Complex complex2 = Complex.NaN;
      Complex complex3 = complex0.sinh();
      Complex complex4 = complex3.conjugate();
      Complex complex5 = complex1.add(complex2);
      double double0 = complex3.abs();
      Complex complex6 = complex3.multiply(484.8127454356137);
      Complex complex7 = complex6.tanh();
      Complex complex8 = complex0.INF.log();
      Complex complex9 = complex2.conjugate();
      double double1 = complex6.abs();
      Complex complex10 = complex7.sinh();
      Complex complex11 = complex7.multiply((-1359.5));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex7.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5715()  throws Throwable  {
    try {
      Complex complex0 = new Complex(6.283185307179586, 6.283185307179586);
      Complex complex1 = new Complex(-0.0, 0.0);
      Complex complex2 = Complex.NaN;
      Complex complex3 = complex0.sinh();
      Complex complex4 = complex3.conjugate();
      Complex complex5 = complex1.add(complex2);
      double double0 = complex3.abs();
      Complex complex6 = complex3.multiply(484.8127454356137);
      Complex complex7 = complex6.tanh();
      Complex complex8 = complex0.INF.log();
      Complex complex9 = complex2.conjugate();
      double double1 = complex6.abs();
      Complex complex10 = complex7.sinh();
      Complex complex11 = Complex.NaN;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex7.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5425()  throws Throwable  {
    try {
      Complex complex0 = new Complex(6.283185307179586, 6.283185307179586);
      Complex complex1 = new Complex(-0.0, 0.0);
      Complex complex2 = complex0.divide(complex1);
      Complex complex3 = complex0.sinh();
      Complex complex4 = complex3.conjugate();
      Complex complex5 = complex1.add(complex2);
      double double0 = complex3.abs();
      Complex complex6 = complex3.acos();
      Complex complex7 = complex3.multiply(484.8127454356137);
      Complex complex8 = complex7.tanh();
      Complex complex9 = complex0.INF.log();
      Complex complex10 = complex2.conjugate();
      Complex complex11 = complex6.ZERO.acos();
      double double1 = complex7.abs();
      Complex complex12 = Complex.NaN;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6749()  throws Throwable  {
    try {
      Complex complex0 = new Complex(6.283185307179586, 6.283185307179586);
      Complex complex1 = new Complex(-0.0, 0.0);
      Complex complex2 = Complex.NaN;
      Complex complex3 = complex0.sinh();
      Complex complex4 = Complex.INF;
      Complex complex5 = complex1.add(complex2);
      double double0 = complex3.abs();
      Complex complex6 = complex3.multiply(484.8127454356137);
      Complex complex7 = complex6.tanh();
      Complex complex8 = complex0.INF.log();
      Complex complex9 = complex2.conjugate();
      double double1 = complex6.abs();
      Complex complex10 = complex7.sinh();
      Complex complex11 = Complex.ONE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex7.add(complex4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7132()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.multiply(859.38041694);
      Complex complex2 = complex0.sqrt1z();
      Complex complex3 = new Complex(1.5707958756306553, 859.38041694);
      Complex complex4 = complex1.I.tan();
      Complex complex5 = new Complex(1.0, 0.0);
      int int0 = complex1.hashCode();
      Complex complex6 = complex5.sqrt();
      Complex complex7 = Complex.ONE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex5.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7343()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.INF.sqrt();
      Complex complex2 = Complex.ONE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex0.ONE.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7787()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.INF.sqrt();
      Complex complex2 = Complex.I;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex0.ONE.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8425()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.multiply(859.38041694);
      Complex complex2 = complex0.sqrt1z();
      Complex complex3 = new Complex(1.5707958756306553, 859.38041694);
      Complex complex4 = complex1.I.tan();
      Complex complex5 = Complex.NaN;
      double double0 = complex5.abs();
      Complex complex6 = complex3.sqrt();
      Complex complex7 = Complex.ONE;
      String string0 = complex2.toString();
      Complex complex8 = complex7.cos();
      Object object0 = complex8.readResolve();
      boolean boolean0 = complex7.isNaN();
      Complex complex9 = complex3.pow(complex7);
      Complex complex10 = Complex.INF;
      Complex complex11 = Complex.ZERO;
      int int0 = complex8.hashCode();
      Complex complex12 = complex6.sqrt();
      Complex complex13 = Complex.ONE;
      Complex complex14 = complex1.add(complex11);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex2.add(complex13);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test995()  throws Throwable  {
    try {
      Complex complex0 = new Complex(6.283185307179586, 6.283185307179586);
      Complex complex1 = new Complex(-0.0, 0.0);
      Complex complex2 = complex0.divide(complex1);
      Complex complex3 = complex0.sinh();
      Complex complex4 = complex3.conjugate();
      Complex complex5 = complex1.add(complex2);
      double double0 = complex3.abs();
      Complex complex6 = complex3.acos();
      Complex complex7 = complex3.multiply(484.8127454356137);
      Complex complex8 = complex7.tanh();
      Complex complex9 = complex2.conjugate();
      double double1 = complex7.abs();
      Complex complex10 = complex8.sinh();
      Complex complex11 = complex8.multiply((-1359.5));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      Complex complex0 = new Complex(6.283185307179586, 6.283185307179586);
      Complex complex1 = complex0.INF.sqrt();
      Complex complex2 = Complex.ONE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex0.ONE.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2614()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = Complex.ONE;
      Complex complex2 = Complex.NaN;
      Complex complex3 = complex1.INF.subtract(complex2);
      Complex complex4 = complex3.NaN.sinh();
      Complex complex5 = complex0.ONE.add_original(complex1);
      Complex complex6 = complex5.ZERO.tanh();
      Complex complex7 = Complex.I;
      double double0 = complex7.INF.abs();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex0.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2885()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.sqrt();
      Complex complex2 = complex0.ZERO.exp();
      Complex complex3 = complex2.ONE.log();
      Complex complex4 = complex1.ZERO.divide(complex0);
      ComplexField complexField0 = complex0.ONE.getField();
      Complex complex5 = complex0.acos();
      Complex complex6 = complex5.NaN.negate();
      Complex complex7 = complex6.INF.asin();
      double double0 = complex1.getArgument();
      Complex complex8 = Complex.ONE;
      Complex complex9 = complex4.createComplex(1899.12513, 1899.12513);
      boolean boolean0 = complex9.isNaN();
      int int0 = complex0.hashCode();
      Complex complex10 = complex9.exp();
      Complex complex11 = complex10.add_original(complex6);
      double double1 = complex9.getReal();
      String string0 = complex10.toString();
      double double2 = complex7.abs();
      Object object0 = complex10.readResolve();
      boolean boolean1 = complex5.equals(complex11);
      Complex complex12 = complex3.tanh();
      Complex complex13 = complex12.ZERO.divide(complex8);
      Complex complex14 = complex5.asin();
      double double3 = complex6.getImaginary();
      Complex complex15 = complex12.asin();
      ComplexField complexField1 = complex0.getField();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3291()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.INF.sqrt1z();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex0.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3115()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.sqrt();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1130()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = Complex.I;
      Complex complex2 = complex0.add_original(complex1);
      Complex complex3 = complex0.I.atan();
      Complex complex4 = complex3.NaN.acos();
      Complex complex5 = complex0.acos();
      Complex complex6 = complex5.subtract(complex0);
      String string0 = complex5.NaN.toString();
      Complex complex7 = complex6.NaN.sin();
      Complex complex8 = complex4.INF.sqrt();
      List<Complex> list0 = complex6.nthRoot(2439);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex5.add(complex8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.INF.sqrt1z();
      Complex complex2 = Complex.ZERO;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex0.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test612()  throws Throwable  {
    try {
      Complex complex0 = new Complex((-1.0), 0.008336750013465571);
      Complex complex1 = complex0.INF.tan();
      Complex complex2 = complex1.I.negate();
      double double0 = complex0.NaN.getArgument();
      boolean boolean0 = complex0.isNaN();
      Complex complex3 = complex0.I.acos();
      Complex complex4 = complex3.I.cos();
      Complex complex5 = complex0.sinh();
      Complex complex6 = complex5.subtract(complex0);
      Object object0 = complex6.readResolve();
      Complex complex7 = complex6.INF.log();
      Complex complex8 = complex3.add(complex5);
      String string0 = complex3.toString();
      int int0 = complex6.hashCode();
      Complex complex9 = complex3.sinh();
      Complex complex10 = complex9.I.pow(complex0);
      Complex complex11 = complex5.asin();
      int int1 = complex4.hashCode();
      Complex complex12 = complex5.createComplex((-1.0), Double.NaN);
      Complex complex13 = complex12.sqrt();
      List<Complex> list0 = complex12.nthRoot(70);
      Complex complex14 = complex10.cosh();
      double double1 = complex7.getArgument();
      double double2 = complex0.getArgument();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex12.add(complex3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test421()  throws Throwable  {
    try {
      Complex complex0 = new Complex((-137.5255020698), (-137.5255020698));
      Complex complex1 = Complex.INF;
      Complex complex2 = Complex.ZERO;
      Complex complex3 = complex2.multiply(1882.789);
      Complex complex4 = complex0.add(complex1);
      Complex complex5 = complex3.INF.atan();
      double double0 = complex2.abs();
      Complex complex6 = complex0.log();
      Complex complex7 = Complex.INF;
      int int0 = complex2.hashCode();
      Object object0 = complex3.readResolve();
      Complex complex8 = complex7.subtract(complex3);
      Complex complex9 = complex1.conjugate();
      List<Complex> list0 = complex8.nthRoot(395);
      Complex complex10 = complex4.sqrt();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex10.add(complex3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.INF.sqrt1z();
      Complex complex2 = complex0.INF.tanh();
      int int0 = complex0.hashCode();
      Complex complex3 = complex0.sqrt();
      Complex complex4 = complex0.acos();
      Complex complex5 = complex3.createComplex((-2379.868162607215), (-362.39297147));
      Complex complex6 = complex5.multiply(complex4);
      Complex complex7 = complex0.ONE.conjugate();
      Complex complex8 = complex3.cos();
      Object object0 = complex4.readResolve();
      Complex complex9 = complex7.atan();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8401()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ONE.exp();
      Complex complex2 = complex0.sqrt();
      Complex complex3 = Complex.I;
      Complex complex4 = complex3.acos();
      String string0 = complex1.toString();
      Complex complex5 = complex2.acos();
      double double0 = complex3.getArgument();
      boolean boolean0 = complex3.isNaN();
      Complex complex6 = complex0.asin();
      Complex complex7 = complex6.NaN.sqrt1z();
      Complex complex8 = Complex.INF;
      double double1 = complex7.getReal();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex2.add(complex0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7731()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      List<Complex> list0 = complex0.nthRoot(743);
      Complex complex1 = complex0.ONE.exp();
      Complex complex2 = complex0.sqrt();
      Complex complex3 = Complex.NaN;
      Complex complex4 = complex3.INF.pow(complex2);
      double double0 = complex3.INF.abs();
      Complex complex5 = complex4.ZERO.cos();
      Complex complex6 = complex2.sqrt();
      Complex complex7 = Complex.NaN;
      Complex complex8 = complex6.sqrt1z();
      Complex complex9 = complex3.sinh();
      Complex complex10 = complex5.add_original(complex4);
      Complex complex11 = complex0.acos();
      double double1 = complex7.getArgument();
      boolean boolean0 = complex5.isNaN();
      Complex complex12 = complex6.asin();
      Complex complex13 = Complex.INF;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex13.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8568()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ONE.exp();
      Complex complex2 = complex0.sqrt();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex2.add(complex1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test382()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      List<Complex> list0 = complex0.nthRoot(743);
      Complex complex1 = complex0.ONE.exp();
      Complex complex2 = complex0.sqrt();
      Complex complex3 = complex1.add_original(complex2);
      Complex complex4 = complex3.INF.pow(complex2);
      double double0 = complex3.INF.abs();
      Complex complex5 = complex4.ZERO.cos();
      Complex complex6 = complex2.sqrt();
      Complex complex7 = Complex.INF;
      Complex complex8 = complex4.subtract(complex7);
      Complex complex9 = complex5.pow(complex3);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex7.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3742()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.ZERO.exp();
      Complex complex2 = complex0.INF.sqrt();
      ComplexField complexField0 = complex0.I.getField();
      Complex complex3 = complex0.add_original(complex2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex0.add(complex2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3028()  throws Throwable  {
    try {
      Complex complex0 = new Complex(0.0, 0.0);
      Complex complex1 = complex0.atan();
      Complex complex2 = complex1.acos();
      double double0 = complex0.getReal();
      Complex complex3 = complex0.sqrt();
      Complex complex4 = complex1.tan();
      Complex complex5 = complex0.add(complex1);
      Complex complex6 = complex5.subtract(complex4);
      ComplexField complexField0 = complex4.getField();
      Complex complex7 = Complex.INF;
      Complex complex8 = complex4.tanh();
      Complex complex9 = complex7.sqrt1z();
      Complex complex10 = complex1.sinh();
      Complex complex11 = complex7.I.add(complex2);
      Complex complex12 = complex3.asin();
      int int0 = complex3.hashCode();
      Complex complex13 = complex4.cos();
      Complex complex14 = Complex.INF;
      Complex complex15 = complex14.acos();
      Complex complex16 = complex2.asin();
      Complex complex17 = complex12.sqrt();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex3.add(complex9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1216()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.INF.sqrt();
      ComplexField complexField0 = complex0.I.getField();
      Complex complex2 = complex0.tan();
      Complex complex3 = complex0.ZERO.sin();
      Complex complex4 = complex2.tanh();
      int int0 = complex1.INF.hashCode();
      Complex complex5 = complex2.sinh();
      Complex complex6 = complex0.divide(complex1);
      Complex complex7 = complex2.log();
      Complex complex8 = complex7.I.asin();
      Complex complex9 = complex0.multiply(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex1.add(complex8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2774()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.ZERO.log();
      double double0 = (-1.0);
      Complex complex2 = complex0.I.acos();
      Complex complex3 = complex2.INF.acos();
      Complex complex4 = new Complex((-1.0), 6.283185307179586);
      Complex complex5 = complex0.NaN.subtract(complex4);
      Complex complex6 = complex5.ONE.conjugate();
      Complex complex7 = complex5.ZERO.acos();
      String string0 = complex0.toString();
      Complex complex8 = complex4.cosh();
      Complex complex9 = complex8.acos();
      Complex complex10 = complex9.sinh();
      Complex complex11 = complex8.sqrt1z();
      Object object0 = complex2.readResolve();
      Complex complex12 = complex5.add(complex6);
      boolean boolean0 = complex6.isNaN();
      Complex complex13 = Complex.NaN;
      Complex complex14 = complex13.conjugate();
      Complex complex15 = complex11.cos();
      Complex complex16 = complex2.sqrt1z();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex10.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2777()  throws Throwable  {
    try {
      Complex complex0 = new Complex(0.0, (-689.05493041));
      Complex complex1 = complex0.NaN.conjugate();
      Complex complex2 = complex1.ONE.conjugate();
      Complex complex3 = complex2.NaN.add_original(complex0);
      String string0 = complex3.NaN.toString();
      Complex complex4 = complex2.I.add(complex0);
      String string1 = complex4.ZERO.toString();
      ComplexField complexField0 = complex4.ZERO.getField();
      Complex complex5 = complex0.sin();
      String string2 = complex5.toString();
      Complex complex6 = complex5.createComplex((-689.05493041), 0.0);
      Complex complex7 = complex6.cos();
      Complex complex8 = complex6.cos();
      Complex complex9 = complex7.NaN.multiply(complex5);
      ComplexField complexField1 = complex4.getField();
      Complex complex10 = complex7.subtract(complex1);
      double double0 = complex8.ZERO.abs();
      Complex complex11 = complex7.exp();
      int int0 = complex0.hashCode();
      ComplexField complexField2 = complex8.getField();
      Complex complex12 = complex0.sqrt();
      int int1 = complex6.ONE.hashCode();
      Complex complex13 = complex12.sqrt1z();
      Complex complex14 = complex12.NaN.atan();
      Complex complex15 = complex5.tan();
      Complex complex16 = complex13.asin();
      Complex complex17 = complex9.multiply(0.0);
      Complex complex18 = complex17.INF.multiply(complex13);
      Complex complex19 = complex17.INF.tan();
      Complex complex20 = complex4.conjugate();
      boolean boolean0 = complex0.isInfinite();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex15.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2286()  throws Throwable  {
    try {
      Complex complex0 = new Complex(0.0, (-689.05493041));
      Complex complex1 = complex0.NaN.conjugate();
      Complex complex2 = complex1.ONE.conjugate();
      Complex complex3 = Complex.INF;
      String string0 = complex3.NaN.toString();
      Complex complex4 = complex2.I.add(complex0);
      String string1 = complex4.ZERO.toString();
      ComplexField complexField0 = complex4.ZERO.getField();
      Complex complex5 = complex0.sin();
      String string2 = complex5.toString();
      Complex complex6 = complex5.createComplex((-689.05493041), 0.0);
      Complex complex7 = complex6.cos();
      Complex complex8 = complex6.cos();
      Complex complex9 = complex7.NaN.multiply(complex5);
      ComplexField complexField1 = complex4.getField();
      Complex complex10 = complex7.subtract(complex1);
      double double0 = complex8.ZERO.abs();
      Complex complex11 = complex7.exp();
      int int0 = complex0.hashCode();
      ComplexField complexField2 = complex8.getField();
      Complex complex12 = complex0.sqrt();
      int int1 = complex8.hashCode();
      Complex complex13 = complex12.sqrt1z();
      Complex complex14 = complex12.NaN.atan();
      Complex complex15 = complex5.tan();
      Complex complex16 = complex13.asin();
      Complex complex17 = complex9.multiply(0.0);
      Complex complex18 = complex17.INF.multiply(complex13);
      Complex complex19 = complex17.INF.tan();
      Complex complex20 = Complex.INF;
      boolean boolean0 = complex0.isInfinite();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex15.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test70()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.sinh();
      Complex complex2 = complex0.sqrt1z();
      Complex complex3 = Complex.ZERO;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex2.add(complex3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14_dup1()  throws Throwable  {
    try {
      Complex complex0 = new Complex(0.0, (-689.05493041));
      Complex complex1 = complex0.NaN.conjugate();
      Complex complex2 = complex1.ONE.conjugate();
      Complex complex3 = complex2.NaN.add_original(complex0);
      String string0 = complex3.NaN.toString();
      Complex complex4 = complex2.I.add(complex0);
      String string1 = complex4.ZERO.toString();
      ComplexField complexField0 = complex4.ZERO.getField();
      Complex complex5 = complex0.sin();
      String string2 = complex5.toString();
      Complex complex6 = complex5.createComplex((-689.05493041), 0.0);
      Complex complex7 = complex6.cos();
      Complex complex8 = complex6.cos();
      Complex complex9 = complex7.NaN.multiply(complex5);
      ComplexField complexField1 = complex4.getField();
      Complex complex10 = complex7.subtract(complex1);
      double double0 = complex8.ZERO.abs();
      Complex complex11 = complex7.exp();
      int int0 = complex0.hashCode();
      ComplexField complexField2 = complex8.getField();
      Complex complex12 = complex0.sqrt();
      int int1 = complex6.ONE.hashCode();
      Complex complex13 = complex12.sqrt1z();
      Complex complex14 = complex12.NaN.atan();
      Complex complex15 = complex5.tan();
      Complex complex16 = complex9.multiply(0.0);
      Complex complex17 = complex16.INF.multiply(complex13);
      Complex complex18 = complex16.INF.tan();
      Complex complex19 = complex4.conjugate();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex15.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11895()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = Complex.ZERO;
      Complex complex2 = complex0.acos();
      List<Complex> list0 = complex1.nthRoot(130);
      Complex complex3 = complex0.ONE.atan();
      Complex complex4 = complex0.INF.conjugate();
      Complex complex5 = complex4.sqrt();
      Complex complex6 = new Complex(130, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex6.add(complex5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11612()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.acos();
      Complex complex2 = complex1.add_original(complex0);
      Complex complex3 = Complex.NaN;
      Complex complex4 = Complex.ONE;
      Complex complex5 = complex4.atan();
      Complex complex6 = new Complex((-623.888), Double.NaN);
      Complex complex7 = complex3.tan();
      Complex complex8 = complex6.INF.add(complex5);
      Complex complex9 = complex4.add(complex3);
      Complex complex10 = Complex.ZERO;
      Complex complex11 = Complex.ZERO;
      boolean boolean0 = complex1.equals(complex11);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex10.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11410()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.acos();
      Complex complex2 = complex1.add_original(complex0);
      Complex complex3 = complex2.I.asin();
      Complex complex4 = Complex.NaN;
      Complex complex5 = Complex.ONE;
      Complex complex6 = complex5.atan();
      Complex complex7 = new Complex((-623.888), Double.NaN);
      Complex complex8 = complex4.tan();
      Complex complex9 = complex5.add(complex4);
      Complex complex10 = Complex.ZERO;
      Complex complex11 = complex5.conjugate();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex10.add(complex7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11185()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.NaN.conjugate();
      Complex complex2 = Complex.ZERO;
      Complex complex3 = complex2.add(complex0);
      Complex complex4 = complex0.acos();
      Complex complex5 = complex4.ZERO.sqrt1z();
      List<Complex> list0 = complex2.nthRoot(130);
      Complex complex6 = complex3.sqrt();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex3.add(complex6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12460()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = Complex.ONE;
      Complex complex2 = complex0.add_original(complex1);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex1.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12213()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      Complex complex1 = Complex.ONE;
      Complex complex2 = complex1.ZERO.add_original(complex0);
      Complex complex3 = complex0.negate();
      double double0 = complex0.abs();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex0.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10921()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = Complex.ONE;
      Complex complex2 = complex0.add_original(complex1);
      Complex complex3 = null;
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex1.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10862()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = Complex.ONE;
      Complex complex2 = complex1.ONE.multiply(complex0);
      Complex complex3 = complex0.add_original(complex1);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex1.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2392()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = Complex.ONE;
      Complex complex2 = complex1.ONE.multiply(complex0);
      Complex complex3 = complex0.add_original(complex1);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex1.add((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4204()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = Complex.ONE;
      Complex complex2 = complex0.add(complex1);
      Complex complex3 = complex2.add_original(complex0);
      Complex complex4 = Complex.NaN;
      Complex complex5 = Complex.ZERO;
      Complex complex6 = complex5.atan();
      Complex complex7 = new Complex(Double.NaN, (-4.84873094346));
      Complex complex8 = complex6.tan();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex5.add(complex7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1095()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.NaN.acos();
      Complex complex2 = complex1.ONE.tan();
      Complex complex3 = complex2.NaN.cosh();
      Complex complex4 = complex2.NaN.cos();
      Complex complex5 = complex0.cos();
      Complex complex6 = complex4.divide(complex2);
      Complex complex7 = complex1.INF.sqrt();
      Complex complex8 = complex4.add(complex5);
      Complex complex9 = complex8.atan();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex2.add(complex7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test646()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.exp();
      Complex complex2 = complex1.INF.conjugate();
      Complex complex3 = complex1.ONE.add(complex0);
      Complex complex4 = complex3.pow(complex1);
      Complex complex5 = complex4.NaN.add(complex0);
      Complex complex6 = complex3.I.sqrt1z();
      Complex complex7 = complex0.add_original(complex1);
      Complex complex8 = complex7.asin();
      Complex complex9 = complex8.log();
      Complex complex10 = complex9.I.sqrt1z();
      Complex complex11 = complex0.asin();
      Complex complex12 = complex11.I.conjugate();
      Complex complex13 = complex10.sqrt();
      Complex complex14 = complex11.tan();
      Complex complex15 = complex3.cosh();
      Complex complex16 = new Complex(2.414213562373095, 678.7690123230868);
      Complex complex17 = complex8.pow(complex16);
      Complex complex18 = new Complex(2.414213562373095, 678.7690123230868);
      double double0 = complex18.getArgument();
      Complex complex19 = complex0.sinh();
      double double1 = complex19.abs();
      double double2 = complex11.abs();
      Complex complex20 = Complex.INF;
      double double3 = complex20.getArgument();
      Complex complex21 = complex14.acos();
      String string0 = complex16.toString();
      Complex complex22 = complex0.conjugate();
      Complex complex23 = complex22.pow(complex7);
      double double4 = complex5.getReal();
      Complex complex24 = complex14.multiply(complex12);
      Complex complex25 = complex10.multiply(Double.NaN);
      Object object0 = complex17.readResolve();
      Complex complex26 = complex4.I.exp();
      Complex complex27 = complex25.acos();
      Complex complex28 = new Complex(0.875, Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex28.add(complex23);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}