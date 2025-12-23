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

public class PassingTests {

public void test7250()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.add(complex0);
      Complex complex2 = complex1.add(complex0);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex1.multiply((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      Complex complex0 = new Complex((-620.2), 0.0);
      Complex complex1 = complex0.ZERO.negate();
      ComplexField complexField0 = complex1.ZERO.getField();
      Complex complex2 = complex0.INF.tanh();
      Complex complex3 = complex0.cos();
      Complex complex4 = complex0.I.negate();
      Complex complex5 = complex4.INF.subtract(complex3);
      Complex complex6 = complex4.I.sqrt();
      Complex complex7 = complex6.I.multiply(0.0);
      Complex complex8 = complex7.ONE.divide(complex2);
      String string0 = complex2.INF.toString();
      Complex complex9 = Complex.ONE;
      Complex complex10 = complex9.NaN.multiply(complex2);
      Complex complex11 = complex3.add(complex9);
      Complex complex12 = complex9.sinh();
      int int0 = 0;
      Complex complex13 = complex7.I.createComplex(1724.671443, (-620.2));
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex12.I.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9081()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      String string0 = complex0.toString();
      Complex complex1 = complex0.conjugate();
      Complex complex2 = complex0.tan();
      Complex complex3 = complex0.cosh();
      Complex complex4 = Complex.INF;
      Complex complex5 = complex4.add(complex0);
      double double0 = complex2.getImaginary();
      Complex complex6 = complex0.acos();
      Complex complex7 = complex2.acos();
      Complex complex8 = complex3.subtract(complex6);
      Complex complex9 = complex1.createComplex(6.283185307179586, (-973.02));
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex9.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      Complex complex0 = new Complex(6.283185307179586, 6.283185307179586);
      Complex complex1 = complex0.negate();
      Complex complex2 = complex1.INF.exp();
      Complex complex3 = complex1.NaN.multiply(6.283185307179586);
      int int0 = complex1.hashCode();
      Complex complex4 = complex1.atan();
      Complex complex5 = complex4.I.pow(complex1);
      Complex complex6 = complex2.acos();
      double double0 = complex4.NaN.abs();
      Complex complex7 = complex2.add_original(complex3);
      String string0 = complex7.INF.toString();
      Complex complex8 = complex4.tanh();
      Complex complex9 = complex8.ONE.sqrt1z();
      double double1 = complex8.ZERO.getArgument();
      Complex complex10 = complex2.log();
      double double2 = complex10.getReal();
      Object object0 = complex6.readResolve();
      Complex complex11 = complex7.multiply(complex10);
      Complex complex12 = complex0.ONE.sqrt();
      Complex complex13 = complex3.ZERO.cos();
      Complex complex14 = complex11.createComplex(0.0, 0.0);
      Complex complex15 = complex14.ZERO.negate();
      ComplexField complexField0 = complex7.getField();
      Complex complex16 = complex6.add(complex1);
      Complex complex17 = complex16.ONE.tan();
      Complex complex18 = complex0.tanh();
      Complex complex19 = complex6.add_original(complex1);
      Complex complex20 = complex19.NaN.conjugate();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex4.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test330()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = Complex.ONE;
      String string0 = complex1.toString();
      Complex complex2 = complex1.add_original(complex0);
      Complex complex3 = complex0.add(complex2);
      double double0 = complex1.abs();
      Complex complex4 = complex0.multiply(1.0);
      Complex complex5 = complex3.multiply(complex1);
      Complex complex6 = Complex.ONE;
      boolean boolean0 = complex6.isNaN();
      Complex complex7 = complex6.pow(complex3);
      double double1 = complex5.abs();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -222
      complex0.nthRoot((-222));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      String string0 = complex0.toString();
      Complex complex1 = complex0.sin();
      int int0 = complex0.hashCode();
      Complex complex2 = complex0.acos();
      Object object0 = complex1.readResolve();
      Complex complex3 = complex2.atan();
      Complex complex4 = complex3.asin();
      String string1 = complex4.NaN.toString();
      Complex complex5 = complex4.add_original(complex3);
      Complex complex6 = complex0.add(complex5);
      double double0 = complex2.ZERO.abs();
      Complex complex7 = complex6.multiply(2102.3);
      Complex complex8 = complex7.ONE.multiply(complex0);
      boolean boolean0 = complex0.isNaN();
      Complex complex9 = complex1.pow(complex6);
      double double1 = complex4.abs();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -222
      complex7.nthRoot((-222));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ZERO.sin();
      Complex complex2 = complex1.ONE.negate();
      double double0 = (-487.87737352942);
      Complex complex3 = new Complex((-3176.621679995), (-487.87737352942));
      Complex complex4 = complex0.INF.add(complex3);
      Complex complex5 = complex4.asin();
      Complex complex6 = complex0.NaN.sqrt1z();
      Complex complex7 = complex6.INF.add_original(complex4);
      Complex complex8 = complex6.ZERO.pow(complex5);
      int int0 = (-1080);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,080
      complex7.ZERO.nthRoot((-1080));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20()  throws Throwable  {
    try {
      Complex complex0 = new Complex(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      Complex complex1 = complex0.NaN.sin();
      Complex complex2 = complex0.ONE.tan();
      Complex complex3 = complex2.I.acos();
      double double0 = complex0.ONE.abs();
      String string0 = complex0.toString();
      Complex complex4 = complex0.NaN.add(complex3);
      Complex complex5 = complex2.ZERO.divide(complex0);
      Complex complex6 = complex3.ONE.tan();
      Complex complex7 = complex3.I.atan();
      Complex complex8 = complex0.sinh();
      List<Complex> list0 = complex3.I.nthRoot(1383);
      Complex complex9 = complex8.exp();
      Complex complex10 = complex9.I.sinh();
      Complex complex11 = complex3.add_original(complex2);
      Complex complex12 = complex2.cos();
      Complex complex13 = complex1.subtract(complex8);
      Complex complex14 = complex13.I.atan();
      Complex complex15 = complex1.negate();
      Complex complex16 = complex8.INF.divide(complex12);
      boolean boolean0 = complex3.isInfinite();
      Complex complex17 = Complex.NaN;
      Complex complex18 = complex15.multiply(complex17);
      Complex complex19 = complex18.ZERO.sin();
      Complex complex20 = complex10.cosh();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex3.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      double double0 = complex0.abs();
      Complex complex1 = complex0.I.createComplex(0.07692307692307693, 0.07692307692307693);
      Complex complex2 = Complex.NaN;
      Complex complex3 = complex2.sin();
      Complex complex4 = complex0.divide(complex2);
      Complex complex5 = complex4.NaN.negate();
      Complex complex6 = complex0.add(complex4);
      Complex complex7 = complex4.I.sin();
      Object object0 = complex5.readResolve();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,478
      complex5.nthRoot((-1478));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test190()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.sqrt1z();
      Complex complex2 = complex1.ZERO.add_original(complex0);
      Complex complex3 = complex2.INF.conjugate();
      double double0 = complex3.ZERO.getArgument();
      Complex complex4 = complex3.ONE.cosh();
      double double1 = complex2.ZERO.abs();
      double double2 = complex1.I.abs();
      Complex complex5 = complex1.ONE.negate();
      Complex complex6 = complex5.I.atan();
      Complex complex7 = complex6.negate();
      int int0 = complex5.NaN.hashCode();
      Complex complex8 = complex0.conjugate();
      Complex complex9 = complex2.add(complex5);
      ComplexField complexField0 = complex6.getField();
      Complex complex10 = complex8.subtract(complex6);
      Complex complex11 = complex7.asin();
      Complex complex12 = complex3.sqrt1z();
      Complex complex13 = new Complex((-0.99867639249141), 6.000000581916957);
      Complex complex14 = complex10.multiply(complex13);
      Complex complex15 = Complex.NaN;
      Complex complex16 = complex15.tan();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -2,410
      complex15.nthRoot((-2410));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      Complex complex0 = new Complex(Double.NaN, 0.0);
      Complex complex1 = new Complex((-2768.4629827030726), Double.NaN);
      Complex complex2 = complex0.INF.sinh();
      Complex complex3 = complex2.NaN.log();
      Complex complex4 = Complex.INF;
      Complex complex5 = complex2.NaN.cos();
      Complex complex6 = complex2.I.divide(complex4);
      Complex complex7 = complex6.divide(complex0);
      Complex complex8 = complex0.INF.negate();
      Complex complex9 = complex0.add_original(complex1);
      Complex complex10 = complex9.I.tanh();
      Complex complex11 = complex0.add(complex9);
      Complex complex12 = Complex.ONE;
      boolean boolean0 = complex0.equals(complex12);
      Object object0 = complex9.ONE.readResolve();
      Object object1 = complex0.readResolve();
      boolean boolean1 = complex12.equals(object1);
      Complex complex13 = complex8.createComplex(Double.NaN, 0.0);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex13.INF.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.ONE.acos();
      Complex complex2 = complex0.sinh();
      Complex complex3 = complex2.INF.multiply(0.0);
      Complex complex4 = complex1.ONE.acos();
      Complex complex5 = complex0.add(complex2);
      int int0 = complex5.ONE.hashCode();
      Complex complex6 = complex2.divide(complex0);
      Complex complex7 = complex2.exp();
      ComplexField complexField0 = complex2.INF.getField();
      Complex complex8 = complex7.NaN.cosh();
      Complex complex9 = complex8.INF.cos();
      Complex complex10 = complex8.NaN.acos();
      double double0 = complex0.abs();
      Complex complex11 = complex1.sin();
      double double1 = complex0.getImaginary();
      Complex complex12 = complex5.conjugate();
      Object object0 = complex5.readResolve();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex0.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = Complex.ZERO;
      Complex complex2 = complex0.tan();
      double double0 = complex0.NaN.abs();
      Complex complex3 = complex0.NaN.add(complex1);
      Complex complex4 = Complex.ZERO;
      Complex complex5 = complex3.INF.subtract(complex4);
      String string0 = complex5.ZERO.toString();
      Object object0 = complex3.ZERO.readResolve();
      Complex complex6 = complex3.add_original(complex1);
      Complex complex7 = complex0.asin();
      double double1 = complex7.abs();
      List<Complex> list0 = complex0.nthRoot(1);
      Complex complex8 = complex0.ZERO.cosh();
      Complex complex9 = complex0.add(complex6);
      Complex complex10 = complex0.cos();
      Complex complex11 = complex7.ZERO.atan();
      double double2 = complex10.getArgument();
      Complex complex12 = complex0.acos();
      boolean boolean0 = complex7.isNaN();
      Complex complex13 = complex10.atan();
      ComplexField complexField0 = complex12.getField();
      Complex complex14 = complex11.asin();
      List<Complex> list1 = complex12.nthRoot(1);
      Object object1 = complex14.readResolve();
      Complex complex15 = complex7.exp();
      double double3 = complex13.abs();
      int int0 = complex14.NaN.hashCode();
      Complex complex16 = complex15.log();
      Complex complex17 = complex7.pow(complex14);
      boolean boolean1 = complex2.equals(complex11);
      Complex complex18 = complex2.multiply((double) 1);
      Complex complex19 = complex7.INF.pow(complex16);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex13.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2929()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = Complex.INF;
      Complex complex2 = complex1.INF.tan();
      Complex complex3 = complex2.log();
      Object object0 = complex1.I.readResolve();
      Complex complex4 = complex1.ZERO.createComplex(1.0, (-3285.403053));
      Complex complex5 = complex0.add_original(complex1);
      Complex complex6 = complex5.ONE.createComplex((-927.0), (-3285.403053));
      Complex complex7 = complex6.I.tanh();
      Complex complex8 = complex7.sin();
      double double0 = complex1.getReal();
      Complex complex9 = complex5.add(complex1);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,007
      complex9.INF.nthRoot((-1007));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1474()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.sinh();
      boolean boolean0 = complex1.isNaN();
      double double0 = complex0.getArgument();
      Complex complex2 = complex1.add(complex0);
      int int0 = complex0.hashCode();
      Complex complex3 = complex0.sin();
      ComplexField complexField0 = complex1.getField();
      String string0 = complex1.toString();
      Complex complex4 = complex3.pow(complex1);
      Complex complex5 = complex1.cosh();
      Complex complex6 = complex1.sinh();
      Complex complex7 = complex6.log();
      Complex complex8 = complex5.subtract(complex1);
      Complex complex9 = complex5.acos();
      Object object0 = new Object();
      boolean boolean1 = complex6.equals(object0);
      Complex complex10 = Complex.NaN;
      Complex complex11 = complex10.negate();
      Complex complex12 = complex4.tan();
      double double1 = complex0.getImaginary();
      Complex complex13 = complex4.atan();
      double double2 = complex4.getImaginary();
      Complex complex14 = complex12.exp();
      ComplexField complexField1 = complex5.getField();
      Complex complex15 = Complex.I;
      Complex complex16 = complex6.pow(complex15);
      Complex complex17 = Complex.ONE;
      Complex complex18 = complex12.negate();
      Complex complex19 = Complex.ZERO;
      Complex complex20 = complex2.subtract(complex19);
      Complex complex21 = complex17.tan();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex21.I.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.tanh();
      Complex complex2 = complex1.ZERO.tanh();
      double double0 = complex0.INF.abs();
      Complex complex3 = complex0.INF.pow(complex1);
      Object object0 = complex1.readResolve();
      Complex complex4 = complex3.I.conjugate();
      Complex complex5 = Complex.ZERO;
      Complex complex6 = Complex.I;
      Complex complex7 = complex5.ZERO.add(complex6);
      Complex complex8 = complex0.subtract(complex5);
      Complex complex9 = complex0.atan();
      int int0 = complex9.hashCode();
      Complex complex10 = complex4.acos();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -68
      complex3.nthRoot((-68));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup2()  throws Throwable  {
    try {
      Complex complex0 = new Complex((-1.0), (-1.0));
      Complex complex1 = complex0.ZERO.sqrt1z();
      Complex complex2 = complex0.ONE.cos();
      Complex complex3 = complex2.add_original(complex0);
      Complex complex4 = complex1.INF.sqrt();
      Complex complex5 = complex0.INF.sin();
      double double0 = complex0.getReal();
      int int0 = complex0.hashCode();
      Complex complex6 = complex0.INF.sqrt();
      ComplexField complexField0 = complex5.INF.getField();
      Complex complex7 = complex6.ZERO.cosh();
      Complex complex8 = complex7.ZERO.tanh();
      Complex complex9 = complex6.NaN.add(complex0);
      Complex complex10 = complex5.I.subtract(complex9);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -2,098
      complex1.nthRoot((-2098));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2280()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.ZERO.log();
      Complex complex2 = complex0.I.acos();
      Complex complex3 = complex2.INF.acos();
      Complex complex4 = new Complex((-1.0), 3259.0902);
      Complex complex5 = complex0.NaN.subtract(complex4);
      Complex complex6 = complex1.add(complex0);
      Complex complex7 = Complex.I;
      Complex complex8 = complex6.add(complex1);
      Complex complex9 = complex5.atan();
      Complex complex10 = Complex.NaN;
      Object object0 = complex10.readResolve();
      Complex complex11 = complex6.createComplex((-1.0), (-136.997193578309));
      Complex complex12 = new Complex((-1.0), 2782.0);
      Complex complex13 = complex4.conjugate();
      Complex complex14 = Complex.ZERO;
      Complex complex15 = Complex.NaN;
      Complex complex16 = complex4.pow(complex11);
      Complex complex17 = complex13.negate();
      Complex complex18 = Complex.ONE;
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex9.pow((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11265()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = Complex.ONE;
      Complex complex2 = Complex.INF;
      Complex complex3 = complex0.add_original(complex1);
      Complex complex4 = complex3.cos();
      Complex complex5 = Complex.INF;
      Complex complex6 = complex5.add(complex0);
      Complex complex7 = complex6.add_original(complex0);
      Complex complex8 = complex6.sinh();
      int int0 = complex1.hashCode();
      boolean boolean0 = complex7.isNaN();
      Complex complex9 = complex1.NaN.tan();
      Complex complex10 = complex5.atan();
      Complex complex11 = complex2.add(complex5);
      ComplexField complexField0 = complex1.getField();
      Complex complex12 = complex11.atan();
      Complex complex13 = complex8.log();
      Complex complex14 = complex6.conjugate();
      Complex complex15 = complex5.asin();
      Complex complex16 = complex7.divide(complex12);
      Complex complex17 = complex2.acos();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex13.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2021()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = Complex.ZERO;
      Complex complex2 = complex0.pow(complex1);
      Object object0 = complex0.NaN.readResolve();
      Complex complex3 = complex0.log();
      List<Complex> list0 = complex3.INF.nthRoot(1);
      Complex complex4 = complex1.I.exp();
      Complex complex5 = complex4.NaN.cosh();
      Complex complex6 = complex3.NaN.conjugate();
      Complex complex7 = complex0.ONE.tan();
      Complex complex8 = complex0.negate();
      Complex complex9 = complex8.I.divide(complex6);
      Complex complex10 = complex8.I.createComplex((-488.4), (-488.4));
      double double0 = complex1.INF.abs();
      boolean boolean0 = complex8.isNaN();
      Complex complex11 = complex3.log();
      Complex complex12 = complex1.sqrt();
      Complex complex13 = complex12.ZERO.exp();
      Complex complex14 = complex12.ZERO.sinh();
      double double1 = complex8.abs();
      Complex complex15 = complex3.sqrt();
      Complex complex16 = complex15.ZERO.exp();
      Complex complex17 = complex6.atan();
      Complex complex18 = complex17.tanh();
      Complex complex19 = Complex.ONE;
      Complex complex20 = complex12.divide(complex19);
      int int0 = complex8.hashCode();
      double double2 = complex12.ZERO.getArgument();
      Complex complex21 = complex10.add(complex6);
      Complex complex22 = Complex.ONE;
      Complex complex23 = complex11.subtract(complex22);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex21.I.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1624()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = Complex.ZERO;
      Complex complex2 = complex0.pow(complex1);
      Object object0 = complex0.NaN.readResolve();
      Complex complex3 = complex0.log();
      List<Complex> list0 = complex3.INF.nthRoot(1);
      Complex complex4 = complex1.I.exp();
      Complex complex5 = Complex.ZERO;
      Complex complex6 = complex3.NaN.conjugate();
      Complex complex7 = complex0.ONE.tan();
      Complex complex8 = complex0.negate();
      Complex complex9 = complex8.I.divide(complex6);
      Complex complex10 = complex8.I.createComplex((-488.4), (-488.4));
      boolean boolean0 = complex8.isNaN();
      Complex complex11 = complex3.log();
      Complex complex12 = complex1.sqrt();
      Complex complex13 = complex12.ZERO.exp();
      Complex complex14 = complex13.ZERO.conjugate();
      Complex complex15 = complex12.ZERO.sinh();
      double double0 = complex8.abs();
      Complex complex16 = complex3.sqrt();
      Complex complex17 = complex16.ZERO.exp();
      Complex complex18 = complex6.atan();
      Complex complex19 = complex18.tanh();
      Complex complex20 = Complex.ONE;
      Complex complex21 = complex12.divide(complex20);
      int int0 = complex8.hashCode();
      double double1 = complex12.ZERO.getArgument();
      Complex complex22 = complex10.add(complex6);
      Complex complex23 = Complex.ONE;
      Complex complex24 = complex11.subtract(complex23);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex22.I.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1447()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = Complex.ZERO;
      Complex complex2 = complex0.pow(complex1);
      Object object0 = complex0.NaN.readResolve();
      Complex complex3 = complex0.log();
      List<Complex> list0 = complex3.INF.nthRoot(1);
      Complex complex4 = complex1.I.exp();
      Complex complex5 = complex4.NaN.cosh();
      Complex complex6 = complex5.I.cosh();
      Complex complex7 = complex3.NaN.conjugate();
      Complex complex8 = complex0.ONE.tan();
      Complex complex9 = complex0.negate();
      Complex complex10 = complex9.I.divide(complex7);
      Complex complex11 = complex9.I.createComplex((-488.4), (-488.4));
      double double0 = complex1.INF.abs();
      boolean boolean0 = complex9.isNaN();
      Complex complex12 = complex3.log();
      Complex complex13 = complex1.sqrt();
      Complex complex14 = complex13.ZERO.exp();
      Complex complex15 = complex13.ZERO.sinh();
      double double1 = complex9.abs();
      Complex complex16 = complex3.sqrt();
      Complex complex17 = complex16.ZERO.exp();
      Complex complex18 = complex7.atan();
      Complex complex19 = complex18.tanh();
      Complex complex20 = Complex.ONE;
      Complex complex21 = complex13.divide(complex20);
      int int0 = complex9.hashCode();
      double double2 = complex13.ZERO.getArgument();
      Complex complex22 = complex11.add(complex7);
      Complex complex23 = Complex.ONE;
      Complex complex24 = complex12.subtract(complex23);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex22.I.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1616()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      double double0 = complex0.ZERO.getArgument();
      boolean boolean0 = complex0.isNaN();
      String string0 = complex0.toString();
      Complex complex1 = Complex.ZERO;
      Complex complex2 = complex0.subtract(complex1);
      ComplexField complexField0 = complex0.getField();
      Complex complex3 = complex2.sin();
      Complex complex4 = complex0.multiply(2.0);
      Complex complex5 = complex2.add(complex0);
      Complex complex6 = new Complex(2.0, 0.0);
      Complex complex7 = complex6.atan();
      Complex complex8 = complex0.subtract(complex6);
      Complex complex9 = complex5.acos();
      double double1 = complex7.abs();
      Complex complex10 = complex6.add_original(complex1);
      Complex complex11 = Complex.INF;
      Complex complex12 = complex2.multiply(2.0);
      Complex complex13 = Complex.ONE;
      Complex complex14 = complex4.conjugate();
      ComplexField complexField1 = complex6.getField();
      Complex complex15 = complex6.sinh();
      Complex complex16 = complex0.sinh();
      Complex complex17 = complex15.sinh();
      Complex complex18 = Complex.ZERO;
      Complex complex19 = complex10.acos();
      boolean boolean1 = complex0.isInfinite();
      Complex complex20 = complex3.cos();
      Complex complex21 = complex9.add_original(complex19);
      Complex complex22 = complex5.add(complex14);
      Complex complex23 = complex9.atan();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      complex17.nthRoot(1002657108);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup1()  throws Throwable  {
    try {
      Complex complex0 = new Complex(0.0, 0.0);
      ComplexField complexField0 = complex0.INF.getField();
      Complex complex1 = complex0.ZERO.tan();
      Complex complex2 = Complex.INF;
      Complex complex3 = complex0.ZERO.cos();
      Complex complex4 = complex2.INF.multiply(1826.232654879);
      Complex complex5 = complex4.I.add(complex2);
      Complex complex6 = complex5.ONE.tan();
      Complex complex7 = complex0.ZERO.cos();
      Complex complex8 = complex2.cos();
      Complex complex9 = complex0.divide(complex2);
      Complex complex10 = complex9.ZERO.multiply(complex4);
      Complex complex11 = complex0.NaN.log();
      String string0 = complex10.ZERO.toString();
      Complex complex12 = complex0.ONE.multiply(0.0);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -360
      complex4.nthRoot((-360));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1439()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.atan();
      double double0 = Double.POSITIVE_INFINITY;
      Complex complex2 = new Complex(Double.POSITIVE_INFINITY, (-4115.85826003359));
      Complex complex3 = complex2.multiply((-4115.85826003359));
      Complex complex4 = complex1.tan();
      Complex complex5 = Complex.ZERO;
      Complex complex6 = complex5.add(complex3);
      Complex complex7 = complex0.conjugate();
      Complex complex8 = complex5.sqrt();
      Complex complex9 = complex4.sqrt();
      Complex complex10 = Complex.ONE;
      Complex complex11 = complex7.add(complex6);
      Complex complex12 = complex5.sqrt1z();
      Complex complex13 = Complex.ZERO;
      Complex complex14 = complex5.cos();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -261,517,128
      complex14.nthRoot((-261517128));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1928()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.acos();
      Complex complex2 = complex0.asin();
      Complex complex3 = complex0.divide(complex2);
      int int0 = complex0.hashCode();
      Complex complex4 = Complex.ONE;
      Complex complex5 = complex4.multiply(complex1);
      Complex complex6 = complex0.atan();
      Complex complex7 = Complex.NaN;
      Complex complex8 = complex7.add(complex4);
      ComplexField complexField0 = complex2.getField();
      Complex complex9 = complex8.sinh();
      Complex complex10 = complex6.conjugate();
      double double0 = complex8.abs();
      Complex complex11 = complex7.acos();
      double double1 = complex6.getReal();
      Complex complex12 = complex4.sinh();
      Complex complex13 = Complex.INF;
      Complex complex14 = complex13.sqrt1z();
      Complex complex15 = complex6.multiply(Double.NaN);
      Complex complex16 = new Complex(Double.NaN, (-1608.0));
      Complex complex17 = new Complex((-288.6911859), 1779.75);
      Complex complex18 = complex17.asin();
      Complex complex19 = complex10.negate();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -277
      complex7.nthRoot((-277));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test242()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      String string0 = complex0.ONE.toString();
      Complex complex1 = new Complex(3648.5992, (-275.4039061905));
      Complex complex2 = complex0.I.add(complex1);
      Complex complex3 = complex2.NaN.cos();
      Complex complex4 = complex3.NaN.subtract(complex1);
      Complex complex5 = complex4.ZERO.negate();
      Complex complex6 = complex0.INF.asin();
      Complex complex7 = complex6.I.divide(complex3);
      Complex complex8 = complex3.exp();
      Complex complex9 = complex6.ZERO.sqrt();
      Complex complex10 = complex1.conjugate();
      ComplexField complexField0 = complex0.getField();
      Complex complex11 = complex7.multiply((-0.16666666666666666));
      Complex complex12 = complex2.asin();
      Complex complex13 = complex4.cos();
      double double0 = complex13.getArgument();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex10.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup2()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.NaN.tanh();
      Complex complex2 = complex1.multiply(complex0);
      Complex complex3 = complex0.ONE.negate();
      double double0 = complex3.I.getArgument();
      Complex complex4 = complex0.ZERO.sin();
      Complex complex5 = complex0.sqrt1z();
      Complex complex6 = complex5.sqrt();
      Complex complex7 = complex6.acos();
      Complex complex8 = complex0.atan();
      double double1 = complex5.abs();
      Complex complex9 = complex5.atan();
      Complex complex10 = complex9.INF.cos();
      Complex complex11 = Complex.I;
      boolean boolean0 = complex8.equals(complex11);
      Complex complex12 = complex2.sinh();
      Complex complex13 = complex12.ZERO.add(complex8);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -581
      complex12.nthRoot((-581));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test783()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.acos();
      Complex complex2 = complex0.acos();
      double double0 = complex2.abs();
      Complex complex3 = complex2.asin();
      Complex complex4 = complex0.tan();
      String string0 = complex1.toString();
      Complex complex5 = complex2.divide(complex4);
      Complex complex6 = complex4.multiply((double) 2028);
      Complex complex7 = complex1.log();
      double double1 = complex2.getArgument();
      Complex complex8 = complex6.add(complex3);
      Complex complex9 = complex5.acos();
      Complex complex10 = complex3.cosh();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -2,331
      complex0.nthRoot((-2331));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.NaN.exp();
      int int0 = complex0.ONE.hashCode();
      Complex complex2 = complex0.NaN.sqrt();
      Complex complex3 = complex0.negate();
      Complex complex4 = complex1.sqrt();
      double double0 = complex4.NaN.getArgument();
      Complex complex5 = complex1.add(complex0);
      Complex complex6 = complex5.I.sqrt1z();
      Complex complex7 = complex1.add_original(complex4);
      Complex complex8 = complex7.NaN.sqrt();
      Complex complex9 = Complex.I;
      boolean boolean0 = complex1.equals(complex9);
      double double1 = complex3.getImaginary();
      Complex complex10 = complex9.tan();
      Complex complex11 = Complex.NaN;
      boolean boolean1 = complex0.equals(complex11);
      Complex complex12 = complex11.negate();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -79
      complex12.nthRoot((-79));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup2()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.atan();
      Complex complex2 = complex0.NaN.multiply(complex1);
      Complex complex3 = complex1.add_original(complex0);
      Complex complex4 = complex0.add(complex1);
      Complex complex5 = complex4.ZERO.createComplex(0.0, (-474.343405890126));
      Complex complex6 = complex1.sin();
      double double0 = complex6.INF.abs();
      double double1 = complex6.INF.abs();
      Complex complex7 = complex3.negate();
      Complex complex8 = complex7.ONE.multiply(complex3);
      Complex complex9 = complex2.INF.sinh();
      int int0 = complex9.INF.hashCode();
      int int1 = complex9.NaN.hashCode();
      Complex complex10 = complex2.ONE.subtract(complex7);
      Complex complex11 = complex7.I.divide(complex3);
      String string0 = complex2.toString();
      Complex complex12 = complex7.NaN.tan();
      Complex complex13 = complex7.ZERO.multiply(0.0);
      Complex complex14 = complex2.exp();
      Complex complex15 = complex7.add(complex3);
      Complex complex16 = complex12.sinh();
      Complex complex17 = complex4.tan();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,576
      complex17.ONE.nthRoot((-1576));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup3()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      String string0 = complex0.I.toString();
      Object object0 = complex0.ZERO.readResolve();
      Complex complex1 = complex0.createComplex(1.5707963267948966, (-1193.4896));
      Complex complex2 = complex0.sinh();
      int int0 = complex2.I.hashCode();
      Complex complex3 = complex0.ZERO.conjugate();
      Complex complex4 = complex1.I.conjugate();
      Complex complex5 = complex0.cosh();
      Complex complex6 = complex5.subtract(complex1);
      Complex complex7 = complex1.subtract(complex0);
      Complex complex8 = complex1.tanh();
      Complex complex9 = complex8.ZERO.conjugate();
      Complex complex10 = complex3.acos();
      double double0 = complex8.I.getArgument();
      Complex complex11 = complex7.exp();
      Complex complex12 = complex3.divide(complex7);
      Complex complex13 = complex3.sqrt1z();
      Complex complex14 = complex3.sinh();
      int int1 = complex3.hashCode();
      Complex complex15 = complex0.subtract(complex2);
      Complex complex16 = complex3.add(complex13);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -3,273
      complex1.nthRoot((-3273));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup3()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = Complex.ZERO;
      Complex complex2 = complex0.ONE.subtract(complex1);
      Complex complex3 = complex2.I.conjugate();
      Complex complex4 = complex0.ZERO.cosh();
      Complex complex5 = complex0.tan();
      int int0 = complex1.I.hashCode();
      int int1 = complex4.hashCode();
      Complex complex6 = complex0.I.negate();
      List<Complex> list0 = complex1.I.nthRoot(659);
      Complex complex7 = complex0.INF.exp();
      Complex complex8 = complex1.createComplex(2.85040095144011776E17, (-4112.149516248815));
      double double0 = complex1.I.getArgument();
      Complex complex9 = complex0.add(complex3);
      Complex complex10 = complex0.tanh();
      Complex complex11 = complex10.INF.createComplex(2812.8862011885194, 0.0);
      Complex complex12 = complex4.multiply(complex2);
      boolean boolean0 = complex9.equals(complex6);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,239
      complex12.nthRoot((-1239));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4058()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      double double0 = complex0.getArgument();
      Complex complex1 = complex0.I.tan();
      Complex complex2 = complex0.sinh();
      Complex complex3 = complex1.add(complex0);
      Complex complex4 = complex1.acos();
      Complex complex5 = Complex.ONE;
      double double1 = complex5.abs();
      boolean boolean0 = complex2.isNaN();
      Complex complex6 = complex1.log();
      String string0 = complex5.toString();
      String string1 = complex6.toString();
      Complex complex7 = complex5.cos();
      Complex complex8 = complex1.pow(complex3);
      Complex complex9 = complex8.sqrt1z();
      Complex complex10 = complex1.asin();
      Complex complex11 = complex0.negate();
      Complex complex12 = Complex.ONE;
      Complex complex13 = Complex.INF;
      Complex complex14 = complex0.multiply(complex2);
      Complex complex15 = Complex.ONE;
      Complex complex16 = Complex.NaN;
      Complex complex17 = Complex.INF;
      Complex complex18 = complex17.conjugate();
      Complex complex19 = Complex.NaN;
      Complex complex20 = complex19.add(complex17);
      Complex complex21 = complex16.acos();
      String string2 = complex21.ONE.toString();
      Complex complex22 = complex2.multiply(0.0);
      Complex complex23 = complex16.sin();
      Complex complex24 = complex8.exp();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex4.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup3()  throws Throwable  {
    try {
      Complex complex0 = new Complex(285.977861012, 285.977861012);
      Complex complex1 = complex0.cosh();
      Complex complex2 = complex0.asin();
      boolean boolean0 = complex0.isInfinite();
      Complex complex3 = Complex.NaN;
      Complex complex4 = complex0.divide(complex3);
      int int0 = (-1720);
      Complex complex5 = complex4.INF.cos();
      Complex complex6 = complex5.ONE.tan();
      Complex complex7 = complex3.ONE.add(complex4);
      Complex complex8 = complex7.ONE.createComplex(0.0, 1724.957946015845);
      Complex complex9 = complex7.INF.negate();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,720
      complex4.ZERO.nthRoot((-1720));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1422()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.ONE.negate();
      Complex complex2 = complex0.asin();
      Complex complex3 = complex0.ONE.pow(complex1);
      Complex complex4 = complex2.I.conjugate();
      Complex complex5 = complex2.add(complex0);
      Complex complex6 = complex1.add(complex4);
      Complex complex7 = complex6.divide(complex1);
      Complex complex8 = complex4.log();
      double double0 = complex2.getReal();
      Complex complex9 = complex1.ONE.negate();
      int int0 = complex3.hashCode();
      Complex complex10 = complex2.asin();
      Complex complex11 = complex10.multiply(complex0);
      double double1 = complex4.getArgument();
      double double2 = complex1.getReal();
      Complex complex12 = complex1.atan();
      Complex complex13 = Complex.ONE;
      boolean boolean0 = complex13.isNaN();
      Complex complex14 = Complex.NaN;
      Complex complex15 = complex14.acos();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -300
      complex11.nthRoot((-300));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      Complex complex1 = complex0.ONE.asin();
      Complex complex2 = complex1.ZERO.add(complex0);
      double double0 = complex0.getArgument();
      Complex complex3 = complex0.NaN.cos();
      Complex complex4 = complex1.add(complex2);
      Object object0 = complex4.I.readResolve();
      Complex complex5 = complex1.sqrt1z();
      Complex complex6 = complex5.INF.negate();
      ComplexField complexField0 = complex5.INF.getField();
      String string0 = complex5.ONE.toString();
      Complex complex7 = complex2.tan();
      Complex complex8 = complex2.NaN.tanh();
      Complex complex9 = complex5.divide(complex7);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,964
      complex7.nthRoot((-1964));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup4()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      double double0 = complex0.getArgument();
      Complex complex1 = complex0.sinh();
      Complex complex2 = complex1.ONE.sqrt();
      Complex complex3 = complex2.I.tanh();
      Complex complex4 = complex1.ONE.sinh();
      int int0 = complex2.ZERO.hashCode();
      Complex complex5 = complex1.INF.asin();
      Complex complex6 = complex0.ONE.sqrt1z();
      Complex complex7 = complex1.createComplex(0.7853981633974483, 0.7853981633974483);
      Complex complex8 = complex7.pow(complex4);
      Complex complex9 = complex6.conjugate();
      Complex complex10 = complex6.I.add_original(complex1);
      Complex complex11 = complex1.tan();
      int int1 = complex11.NaN.hashCode();
      Complex complex12 = complex9.I.cosh();
      int int2 = complex12.ZERO.hashCode();
      Complex complex13 = complex11.negate();
      Complex complex14 = complex1.multiply(0.7853981633974483);
      Complex complex15 = complex10.INF.add(complex8);
      Complex complex16 = complex10.INF.divide(complex4);
      Complex complex17 = complex0.log();
      double double1 = complex10.getReal();
      int int3 = complex17.hashCode();
      Complex complex18 = complex17.asin();
      Complex complex19 = complex18.NaN.multiply(complex10);
      double double2 = complex18.ONE.getArgument();
      double double3 = complex9.getReal();
      Complex complex20 = complex1.atan();
      boolean boolean0 = complex20.isNaN();
      Complex complex21 = complex4.acos();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -300
      complex14.nthRoot((-300));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Object object0 = complex0.readResolve();
      Complex complex1 = complex0.log();
      Complex complex2 = complex1.ZERO.conjugate();
      Complex complex3 = complex2.cosh();
      ComplexField complexField0 = complex0.getField();
      boolean boolean0 = complex0.isInfinite();
      Complex complex4 = complex1.ZERO.sinh();
      int int0 = complex1.hashCode();
      double double0 = complex4.ONE.getArgument();
      Complex complex5 = complex1.INF.subtract(complex0);
      Complex complex6 = complex0.pow(complex1);
      Complex complex7 = complex6.ONE.sin();
      Complex complex8 = complex7.ZERO.log();
      Complex complex9 = complex8.INF.asin();
      double double1 = complex0.abs();
      Complex complex10 = complex0.ZERO.pow(complex2);
      Complex complex11 = complex10.ONE.divide(complex7);
      boolean boolean1 = complex6.equals(complex4);
      Complex complex12 = complex6.sin();
      Complex complex13 = complex4.tan();
      double double2 = complex4.getImaginary();
      Complex complex14 = complex0.add(complex12);
      int int1 = complex1.hashCode();
      Complex complex15 = complex14.log();
      Complex complex16 = complex15.sqrt1z();
      Complex complex17 = complex7.ZERO.log();
      Complex complex18 = complex17.subtract(complex6);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex7.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1949()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      double double0 = complex0.getReal();
      double double1 = complex0.getReal();
      Complex complex1 = Complex.ZERO;
      Complex complex2 = complex1.atan();
      Complex complex3 = complex0.acos();
      int int0 = complex0.hashCode();
      Complex complex4 = Complex.ONE;
      ComplexField complexField0 = complex0.ZERO.getField();
      Complex complex5 = complex4.createComplex(Double.POSITIVE_INFINITY, 0.0);
      Complex complex6 = Complex.I;
      Complex complex7 = complex6.subtract(complex3);
      int int1 = complex3.hashCode();
      double double2 = complex4.getImaginary();
      Complex complex8 = complex5.I.add(complex4);
      double double3 = complex3.getArgument();
      double double4 = complex0.abs();
      double double5 = complex5.getArgument();
      int int2 = complex4.hashCode();
      Complex complex9 = complex5.sqrt();
      Complex complex10 = complex1.exp();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex5.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test910()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = Complex.ZERO;
      boolean boolean0 = complex0.isInfinite();
      Complex complex2 = complex0.exp();
      Complex complex3 = Complex.ZERO;
      Complex complex4 = complex0.sin();
      Object object0 = complex3.readResolve();
      Complex complex5 = Complex.INF;
      boolean boolean1 = complex3.equals(complex5);
      String string0 = complex1.toString();
      Complex complex6 = complex4.add(complex3);
      Complex complex7 = complex4.negate();
      Complex complex8 = complex2.conjugate();
      Complex complex9 = complex1.cosh();
      Complex complex10 = complex6.add(complex9);
      Complex complex11 = complex10.subtract(complex3);
      Complex complex12 = complex9.acos();
      Complex complex13 = complex9.createComplex(6.283185307179586, 605.515);
      Complex complex14 = complex8.multiply(complex3);
      Complex complex15 = complex10.asin();
      Complex complex16 = complex7.sin();
      Complex complex17 = complex11.sqrt();
      Complex complex18 = complex7.createComplex(605.515, 6.283185307179586);
      int int0 = complex8.hashCode();
      double double0 = complex0.getReal();
      Complex complex19 = Complex.I;
      Complex complex20 = complex19.sqrt();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      complex19.nthRoot(2147479267);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = Complex.NaN;
      Complex complex2 = complex1.NaN.acos();
      Complex complex3 = complex0.ONE.add(complex1);
      int int0 = 0;
      Complex complex4 = complex0.cos();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex0.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      double double0 = complex0.abs();
      int int0 = complex0.ZERO.hashCode();
      Complex complex1 = Complex.I;
      Complex complex2 = complex0.subtract(complex1);
      Complex complex3 = complex0.INF.add(complex1);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,752
      complex2.nthRoot((-1752));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test74()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.NaN.tanh();
      Complex complex2 = complex0.conjugate();
      Complex complex3 = complex0.I.add_original(complex2);
      Object object0 = complex3.I.readResolve();
      double double0 = complex3.ZERO.abs();
      Complex complex4 = complex1.tanh();
      Complex complex5 = complex3.I.add(complex1);
      double double1 = complex2.I.getArgument();
      Complex complex6 = complex1.ONE.add(complex3);
      int int0 = (-693);
      Complex complex7 = complex0.conjugate();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -693
      complex0.nthRoot((-693));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12_dup2()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.NaN.createComplex((-563.244301686), 2205.17347024);
      ComplexField complexField0 = complex0.getField();
      Complex complex2 = complex0.multiply(complex1);
      Complex complex3 = complex2.INF.createComplex(2205.17347024, 2205.17347024);
      Complex complex4 = complex1.INF.sinh();
      Complex complex5 = complex0.createComplex(2205.17347024, (-2001.16891711106));
      Complex complex6 = complex5.ONE.sqrt1z();
      ComplexField complexField1 = complex0.getField();
      Complex complex7 = complex0.multiply(complex1);
      Complex complex8 = complex5.atan();
      Complex complex9 = complex8.I.multiply(0.0);
      Complex complex10 = complex1.sinh();
      Complex complex11 = complex8.add(complex7);
      Complex complex12 = complex7.ONE.conjugate();
      Complex complex13 = complex12.NaN.conjugate();
      Complex complex14 = complex8.multiply(2205.17347024);
      boolean boolean0 = complex11.isInfinite();
      Complex complex15 = complex5.NaN.sqrt();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -102
      complex15.NaN.nthRoot((-102));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test394()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = Complex.ONE;
      Complex complex2 = complex0.I.add(complex1);
      List<Complex> list0 = complex2.I.nthRoot(286);
      Complex complex3 = new Complex(913.526339504206, 687.00444);
      Complex complex4 = complex0.NaN.tan();
      Complex complex5 = complex0.multiply(complex3);
      Complex complex6 = complex5.ZERO.tanh();
      Complex complex7 = complex5.ONE.divide(complex3);
      Complex complex8 = complex2.subtract(complex6);
      Complex complex9 = complex3.add(complex2);
      boolean boolean0 = complex9.isNaN();
      Complex complex10 = complex3.multiply(complex0);
      Object object0 = complex10.ZERO.readResolve();
      Complex complex11 = Complex.ONE;
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex1.divide((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test151()  throws Throwable  {
    try {
      Complex complex0 = new Complex(1550.0933666975, 1550.0933666975);
      Complex complex1 = Complex.INF;
      Complex complex2 = complex0.ZERO.add_original(complex1);
      double double0 = complex1.abs();
      Complex complex3 = complex0.asin();
      double double1 = complex1.getArgument();
      double double2 = complex0.getArgument();
      Complex complex4 = complex1.tanh();
      Complex complex5 = complex2.pow(complex4);
      Complex complex6 = complex2.sqrt1z();
      Complex complex7 = complex2.add(complex3);
      boolean boolean0 = complex3.isInfinite();
      Complex complex8 = Complex.ONE;
      Complex complex9 = complex7.sinh();
      Complex complex10 = complex4.subtract(complex7);
      Complex complex11 = complex3.sin();
      double double3 = complex9.getImaginary();
      double double4 = complex8.getImaginary();
      Object object0 = complex4.readResolve();
      Complex complex12 = complex5.subtract(complex3);
      double double5 = complex7.getReal();
      Complex complex13 = complex4.cosh();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,302
      complex10.nthRoot((-1302));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.INF.createComplex((-929.118486104), 292.1444);
      double double0 = complex1.abs();
      ComplexField complexField0 = complex0.getField();
      Complex complex2 = complex1.ONE.cos();
      Complex complex3 = complex0.exp();
      Complex complex4 = complex3.I.acos();
      double double1 = complex1.getImaginary();
      Complex complex5 = complex1.asin();
      Complex complex6 = complex2.sqrt1z();
      Complex complex7 = complex6.divide(complex4);
      Complex complex8 = complex5.I.cosh();
      double double2 = complex1.getReal();
      Complex complex9 = complex8.ONE.multiply(292.1444);
      Complex complex10 = complex4.cosh();
      Complex complex11 = complex2.cosh();
      int int0 = complex5.hashCode();
      double double3 = complex10.getArgument();
      Complex complex12 = complex0.atan();
      Complex complex13 = complex5.add(complex11);
      double double4 = complex12.getImaginary();
      double double5 = complex1.abs();
      Complex complex14 = complex11.add(complex13);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -45
      complex8.nthRoot((-45));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup5()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.conjugate();
      Complex complex2 = complex0.sinh();
      Complex complex3 = complex2.INF.multiply(complex1);
      Complex complex4 = Complex.INF;
      Complex complex5 = complex3.NaN.subtract(complex4);
      List<Complex> list0 = complex5.ZERO.nthRoot(1282);
      double double0 = complex1.ONE.abs();
      Complex complex6 = complex3.I.createComplex(2914.9851706, 0.0);
      Complex complex7 = new Complex(554.9, 0.0);
      ComplexField complexField0 = complex7.INF.getField();
      Complex complex8 = complex6.INF.add(complex7);
      Complex complex9 = complex0.pow(complex1);
      Complex complex10 = complex1.ZERO.add_original(complex2);
      Complex complex11 = complex0.createComplex(1548.3972709, 1548.3972709);
      Complex complex12 = complex11.negate();
      String string0 = complex12.ZERO.toString();
      Complex complex13 = complex12.add(complex1);
      Complex complex14 = complex9.ZERO.acos();
      List<Complex> list1 = complex13.NaN.nthRoot(1);
      Complex complex15 = complex9.sqrt();
      Complex complex16 = complex15.INF.tanh();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,927
      complex0.nthRoot((-1927));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test925()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      Complex complex1 = complex0.ZERO.asin();
      Complex complex2 = complex0.multiply(complex1);
      double double0 = complex1.getArgument();
      Complex complex3 = complex1.add(complex2);
      Complex complex4 = complex0.subtract(complex3);
      Complex complex5 = new Complex(-0.0, -0.0);
      Complex complex6 = complex0.multiply(complex3);
      Complex complex7 = complex4.add_original(complex2);
      Complex complex8 = complex1.sqrt();
      boolean boolean0 = complex6.isNaN();
      Complex complex9 = complex5.add(complex8);
      Complex complex10 = complex6.exp();
      Complex complex11 = complex0.acos();
      Object object0 = complex2.readResolve();
      Complex complex12 = complex4.atan();
      Complex complex13 = complex6.add(complex3);
      Complex complex14 = complex1.asin();
      Complex complex15 = complex14.sinh();
      Complex complex16 = complex11.log();
      double double1 = complex11.getArgument();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -425
      complex7.nthRoot((-425));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      boolean boolean0 = complex0.isNaN();
      Complex complex1 = Complex.I;
      Complex complex2 = complex0.INF.multiply(complex1);
      double double0 = complex1.ONE.getArgument();
      Complex complex3 = complex0.add(complex1);
      Complex complex4 = complex3.subtract(complex0);
      Complex complex5 = Complex.NaN;
      Complex complex6 = complex3.ONE.multiply(complex5);
      Complex complex7 = complex5.INF.add_original(complex3);
      Complex complex8 = complex7.I.sqrt();
      boolean boolean1 = complex0.isNaN();
      Complex complex9 = complex2.add(complex5);
      Complex complex10 = complex9.exp();
      Complex complex11 = complex2.I.acos();
      Object object0 = complex1.readResolve();
      Complex complex12 = complex9.atan();
      Complex complex13 = complex9.add(complex0);
      Complex complex14 = complex8.asin();
      double double1 = complex10.getArgument();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -5,475
      complex3.nthRoot((-5475));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1647()  throws Throwable  {
    try {
      Complex complex0 = new Complex(0.0, 0.0);
      Complex complex1 = Complex.INF;
      Complex complex2 = complex0.add_original(complex1);
      Complex complex3 = complex2.add(complex0);
      int int0 = (-365);
      Complex complex4 = null;
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex2.subtract((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test88_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      Complex complex1 = complex0.INF.log();
      Complex complex2 = new Complex(0.3999999761581421, 0.3999999761581421);
      Complex complex3 = complex1.ONE.conjugate();
      Complex complex4 = complex3.I.log();
      Complex complex5 = complex0.subtract(complex2);
      Complex complex6 = complex5.I.atan();
      Complex complex7 = complex2.ZERO.sinh();
      Complex complex8 = complex2.tan();
      boolean boolean0 = complex0.equals(complex1);
      Complex complex9 = complex1.negate();
      Complex complex10 = complex9.INF.sqrt();
      String string0 = complex8.ONE.toString();
      double double0 = complex10.I.abs();
      Complex complex11 = complex8.createComplex(0.3999999761581421, 0.3999999761581421);
      String string1 = complex9.toString();
      Complex complex12 = complex10.add(complex9);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,311
      complex1.nthRoot((-1311));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      Complex complex1 = new Complex(880.387569959711, (-2.356194490192345));
      Complex complex2 = complex1.ONE.asin();
      Complex complex3 = complex0.NaN.pow(complex1);
      Complex complex4 = complex3.ONE.add(complex0);
      Complex complex5 = complex3.NaN.pow(complex1);
      Complex complex6 = complex0.negate();
      boolean boolean0 = complex6.equals(complex0);
      Complex complex7 = complex2.INF.cosh();
      double double0 = complex2.abs();
      Complex complex8 = complex2.cosh();
      Complex complex9 = complex8.INF.acos();
      String string0 = complex8.toString();
      Complex complex10 = complex1.tanh();
      Complex complex11 = Complex.ONE;
      Object object0 = complex11.readResolve();
      Complex complex12 = complex11.INF.log();
      boolean boolean1 = complex3.equals(object0);
      Complex complex13 = complex8.ZERO.exp();
      Complex complex14 = complex3.subtract(complex11);
      Complex complex15 = complex3.multiply(complex5);
      Complex complex16 = complex10.acos();
      ComplexField complexField0 = complex5.getField();
      Complex complex17 = complex12.negate();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,325
      complex8.nthRoot((-1325));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup6()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      Complex complex1 = complex0.exp();
      Complex complex2 = complex0.add(complex1);
      Complex complex3 = complex1.multiply(complex2);
      Object object0 = complex2.readResolve();
      Complex complex4 = complex2.NaN.tan();
      double double0 = complex2.ZERO.abs();
      Complex complex5 = complex1.I.sin();
      Complex complex6 = complex5.ZERO.multiply(4070.383183118609);
      boolean boolean0 = complex2.equals(object0);
      Complex complex7 = complex2.sinh();
      Complex complex8 = complex7.exp();
      Complex complex9 = complex5.NaN.sinh();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -981
      complex3.nthRoot((-981));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5399()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      int int0 = complex0.I.hashCode();
      Complex complex1 = complex0.log();
      Complex complex2 = complex1.cosh();
      Complex complex3 = complex2.pow(complex0);
      Complex complex4 = complex0.add(complex3);
      boolean boolean0 = complex3.equals(complex4);
      Complex complex5 = complex0.conjugate();
      Complex complex6 = (Complex)complex1.readResolve();
      Complex complex7 = complex5.atan();
      Complex complex8 = complex1.add_original(complex0);
      Complex complex9 = complex6.tanh();
      Complex complex10 = Complex.ONE;
      Complex complex11 = complex10.asin();
      Complex complex12 = complex7.asin();
      Complex complex13 = Complex.ZERO;
      Complex complex14 = complex10.conjugate();
      Complex complex15 = Complex.NaN;
      Complex complex16 = complex15.exp();
      boolean boolean1 = complex1.isNaN();
      Complex complex17 = Complex.INF;
      int int1 = complex10.hashCode();
      double double0 = complex0.abs();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex14.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5378()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      int int0 = complex0.I.hashCode();
      Complex complex1 = complex0.log();
      Complex complex2 = complex1.cosh();
      Complex complex3 = complex2.pow(complex0);
      Complex complex4 = complex0.add(complex3);
      boolean boolean0 = complex3.equals(complex4);
      Complex complex5 = complex0.conjugate();
      Object object0 = complex1.readResolve();
      Complex complex6 = complex5.atan();
      Complex complex7 = complex1.add_original(complex0);
      Complex complex8 = complex1.tanh();
      Complex complex9 = Complex.ONE;
      Complex complex10 = complex9.asin();
      Complex complex11 = complex6.asin();
      Complex complex12 = Complex.ZERO;
      Complex complex13 = complex9.conjugate();
      Complex complex14 = Complex.NaN;
      Complex complex15 = complex14.exp();
      boolean boolean1 = complex1.isNaN();
      Complex complex16 = Complex.INF;
      int int1 = complex9.hashCode();
      double double0 = complex0.abs();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex13.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test420()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.log();
      Complex complex2 = Complex.I;
      Complex complex3 = complex2.add_original(complex0);
      Complex complex4 = complex1.add(complex3);
      ComplexField complexField0 = complex0.getField();
      Complex complex5 = complex4.acos();
      Complex complex6 = Complex.NaN;
      Object object0 = complex6.readResolve();
      Complex complex7 = complex6.conjugate();
      double double0 = complex6.getImaginary();
      Complex complex8 = Complex.I;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      complex8.nthRoot(5551);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2993()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      double double0 = complex0.ZERO.getArgument();
      Complex complex1 = complex0.tan();
      Complex complex2 = complex1.ONE.add(complex0);
      Complex complex3 = complex2.NaN.add(complex1);
      Complex complex4 = complex2.acos();
      Complex complex5 = complex0.sqrt1z();
      Complex complex6 = complex5.I.subtract(complex1);
      List<Complex> list0 = complex6.ZERO.nthRoot(952);
      Complex complex7 = complex6.ZERO.multiply(0.0);
      Complex complex8 = complex2.I.createComplex(952, 952);
      Complex complex9 = Complex.INF;
      Object object0 = complex9.ONE.readResolve();
      Complex complex10 = complex5.negate();
      Complex complex11 = complex3.tan();
      Complex complex12 = complex11.NaN.multiply(complex6);
      double double1 = complex0.getReal();
      Complex complex13 = complex4.sqrt();
      Complex complex14 = complex13.I.sinh();
      double double2 = complex10.getImaginary();
      Complex complex15 = complex6.log();
      Complex complex16 = complex5.ONE.add_original(complex14);
      Complex complex17 = complex9.asin();
      boolean boolean0 = complex8.isNaN();
      Complex complex18 = complex7.pow(complex2);
      Complex complex19 = Complex.INF;
      Complex complex20 = complex2.NaN.add_original(complex13);
      Complex complex21 = complex19.pow(complex8);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex8.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2842()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      double double0 = complex0.ZERO.getArgument();
      Complex complex1 = complex0.tan();
      Complex complex2 = complex1.ONE.add(complex0);
      Complex complex3 = complex2.NaN.add(complex1);
      Complex complex4 = complex2.acos();
      Complex complex5 = complex0.sqrt1z();
      Complex complex6 = complex5.I.subtract(complex1);
      List<Complex> list0 = complex6.ZERO.nthRoot(952);
      Complex complex7 = complex6.ZERO.multiply(0.0);
      Complex complex8 = complex2.I.createComplex(952, 952);
      Complex complex9 = Complex.INF;
      Object object0 = complex9.ONE.readResolve();
      Complex complex10 = complex5.negate();
      Complex complex11 = complex3.tan();
      Complex complex12 = complex11.NaN.multiply(complex6);
      double double1 = complex0.getReal();
      Complex complex13 = complex4.sqrt();
      Complex complex14 = complex13.I.sinh();
      double double2 = complex10.getImaginary();
      Complex complex15 = complex6.log();
      Complex complex16 = complex9.asin();
      ComplexField complexField0 = complex16.ZERO.getField();
      boolean boolean0 = complex8.isNaN();
      Complex complex17 = complex7.pow(complex2);
      Complex complex18 = Complex.INF;
      Complex complex19 = complex6.cos();
      Complex complex20 = complex2.add_original(complex1);
      double double3 = complex10.getImaginary();
      Complex complex21 = complex2.atan();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex19.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.ZERO.cosh();
      Complex complex2 = complex0.I.sinh();
      Complex complex3 = Complex.ZERO;
      Complex complex4 = complex2.I.divide(complex3);
      Complex complex5 = complex1.NaN.log();
      Complex complex6 = complex1.ONE.sqrt1z();
      Complex complex7 = complex6.I.sin();
      Object object0 = complex0.readResolve();
      Complex complex8 = Complex.ONE;
      Complex complex9 = complex1.ZERO.log();
      Complex complex10 = complex1.I.cos();
      ComplexField complexField0 = complex8.getField();
      Complex complex11 = complex1.NaN.multiply(complex3);
      int int0 = complex11.hashCode();
      Complex complex12 = complex0.add_original(complex8);
      Complex complex13 = complex12.add(complex8);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex13.multiply((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup7()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.conjugate();
      Complex complex2 = complex0.multiply(412.5633);
      Complex complex3 = complex0.cos();
      Complex complex4 = complex2.pow(complex3);
      Complex complex5 = complex1.add(complex2);
      Complex complex6 = complex2.sin();
      Complex complex7 = complex6.NaN.subtract(complex4);
      Complex complex8 = complex6.NaN.subtract(complex3);
      Complex complex9 = complex8.ZERO.asin();
      Complex complex10 = complex8.INF.exp();
      Complex complex11 = complex5.ONE.negate();
      List<Complex> list0 = complex11.ONE.nthRoot(1203);
      Complex complex12 = complex6.ONE.conjugate();
      Complex complex13 = complex1.ZERO.tan();
      Complex complex14 = complex12.I.asin();
      double double0 = complex5.abs();
      Complex complex15 = complex5.atan();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,420
      complex15.I.nthRoot((-1420));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test134()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = Complex.ONE;
      Complex complex2 = complex0.INF.divide(complex1);
      Complex complex3 = complex0.exp();
      Complex complex4 = complex0.pow(complex1);
      Complex complex5 = complex1.sqrt1z();
      int int0 = complex3.hashCode();
      Complex complex6 = complex3.tanh();
      Complex complex7 = complex0.add(complex6);
      Complex complex8 = complex5.subtract(complex7);
      double double0 = complex3.getReal();
      double double1 = complex7.abs();
      Complex complex9 = Complex.INF;
      Complex complex10 = complex9.sqrt1z();
      Complex complex11 = Complex.INF;
      Complex complex12 = complex0.sinh();
      Complex complex13 = Complex.ZERO;
      int int1 = complex13.hashCode();
      Complex complex14 = Complex.ZERO;
      Complex complex15 = complex14.add(complex7);
      Complex complex16 = new Complex(2590.514, (-1852.43));
      Complex complex17 = complex16.tan();
      boolean boolean0 = complex6.equals(complex12);
      Complex complex18 = complex12.log();
      Complex complex19 = complex18.multiply(complex11);
      Complex complex20 = complex1.sinh();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex13.divide((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12_dup3()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = Complex.I;
      Complex complex2 = complex1.NaN.conjugate();
      int int0 = complex2.INF.hashCode();
      Complex complex3 = complex0.ONE.add_original(complex1);
      Complex complex4 = Complex.ZERO;
      Complex complex5 = complex0.divide(complex4);
      Complex complex6 = Complex.ZERO;
      double double0 = complex1.INF.abs();
      boolean boolean0 = complex1.equals(complex6);
      Complex complex7 = complex5.sin();
      Complex complex8 = complex7.I.exp();
      Complex complex9 = complex7.exp();
      Complex complex10 = complex5.add(complex9);
      Complex complex11 = complex5.cos();
      Complex complex12 = complex9.NaN.add_original(complex0);
      Complex complex13 = complex12.ZERO.cos();
      Complex complex14 = complex5.NaN.asin();
      Complex complex15 = Complex.NaN;
      Complex complex16 = complex9.ONE.tan();
      Complex complex17 = complex14.ONE.add_original(complex15);
      Complex complex18 = complex0.subtract(complex9);
      Complex complex19 = complex4.INF.acos();
      int int1 = 0;
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex19.ZERO.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = Complex.I;
      Complex complex2 = complex1.INF.add_original(complex0);
      Complex complex3 = complex2.ONE.conjugate();
      Complex complex4 = complex3.INF.divide(complex0);
      boolean boolean0 = complex0.equals(complex1);
      Complex complex5 = complex1.sqrt1z();
      String string0 = complex5.ONE.toString();
      Complex complex6 = complex5.NaN.divide(complex3);
      Complex complex7 = complex4.ZERO.sin();
      Complex complex8 = complex4.NaN.exp();
      Complex complex9 = complex0.acos();
      Complex complex10 = complex2.divide(complex9);
      double double0 = complex10.NaN.abs();
      Complex complex11 = new Complex(0.0, 2501.848);
      Complex complex12 = complex11.tan();
      Complex complex13 = complex11.NaN.tanh();
      Complex complex14 = complex11.NaN.multiply(2501.848);
      Complex complex15 = complex3.add(complex11);
      Complex complex16 = complex15.I.divide(complex4);
      double double1 = complex10.getReal();
      Complex complex17 = complex10.I.pow(complex2);
      Complex complex18 = complex15.asin();
      Complex complex19 = complex15.add(complex8);
      Complex complex20 = complex15.multiply(1940.5744567935378);
      double double2 = complex10.getReal();
      Complex complex21 = complex12.tan();
      Complex complex22 = complex14.sqrt();
      boolean boolean1 = complex20.isInfinite();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,125
      complex3.nthRoot((-1125));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3621()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.NaN.atan();
      Complex complex2 = complex1.ZERO.add(complex0);
      Complex complex3 = complex0.atan();
      Complex complex4 = complex0.sqrt();
      Complex complex5 = complex1.asin();
      Complex complex6 = complex5.acos();
      Complex complex7 = complex1.sqrt();
      Complex complex8 = complex7.ONE.cosh();
      double double0 = 837.91396378;
      Complex complex9 = complex1.multiply(837.91396378);
      Complex complex10 = complex5.tanh();
      Complex complex11 = complex4.asin();
      Complex complex12 = complex2.sin();
      Complex complex13 = complex11.tan();
      Complex complex14 = complex1.negate();
      Complex complex15 = null;
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex11.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12_dup4()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = Complex.INF;
      Complex complex2 = complex1.INF.negate();
      Complex complex3 = complex0.INF.multiply(complex1);
      ComplexField complexField0 = complex0.getField();
      Complex complex4 = complex0.acos();
      Complex complex5 = complex4.add(complex3);
      Complex complex6 = complex5.I.exp();
      int int0 = 0;
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex6.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2654()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.asin();
      Complex complex2 = complex0.acos();
      Complex complex3 = complex2.sqrt1z();
      Object object0 = complex2.readResolve();
      Complex complex4 = complex3.subtract(complex0);
      Complex complex5 = complex2.divide(complex1);
      String string0 = complex2.toString();
      Complex complex6 = complex1.sqrt1z();
      Complex complex7 = complex4.add_original(complex0);
      Complex complex8 = new Complex(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      Complex complex9 = complex8.sin();
      Object object1 = complex9.readResolve();
      Complex complex10 = complex1.multiply(Double.POSITIVE_INFINITY);
      Complex complex11 = complex4.sqrt1z();
      Complex complex12 = complex1.multiply(complex0);
      Complex complex13 = complex10.exp();
      Complex complex14 = complex7.tan();
      Complex complex15 = complex4.tan();
      Complex complex16 = complex0.add(complex14);
      Complex complex17 = Complex.ZERO;
      Complex complex18 = complex17.createComplex((-3745.058), Double.POSITIVE_INFINITY);
      Complex complex19 = complex17.createComplex(Double.POSITIVE_INFINITY, (-3745.058));
      Object object2 = complex10.readResolve();
      Object object3 = new Object();
      Object object4 = new Object();
      boolean boolean0 = complex19.equals(object4);
      double double0 = complex2.getImaginary();
      Complex complex20 = Complex.I;
      Complex complex21 = complex20.acos();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -965
      complex20.nthRoot((-965));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3667()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.conjugate();
      Complex complex2 = complex1.createComplex(1.5707963267948966, (-436.56));
      Complex complex3 = complex1.negate();
      Complex complex4 = complex1.log();
      Complex complex5 = complex2.atan();
      Complex complex6 = complex1.cos();
      Complex complex7 = complex0.acos();
      double double0 = complex2.getReal();
      boolean boolean0 = complex6.isNaN();
      Complex complex8 = complex0.atan();
      ComplexField complexField0 = complex7.getField();
      Complex complex9 = complex1.add(complex8);
      Complex complex10 = Complex.ONE;
      Complex complex11 = complex10.createComplex(2063.68309657402, 1.5707963267948966);
      Complex complex12 = complex11.ONE.createComplex((-436.56), 0.0);
      double double1 = complex10.getImaginary();
      Complex complex13 = Complex.NaN;
      boolean boolean1 = complex6.equals(complex8);
      Complex complex14 = Complex.I;
      Complex complex15 = new Complex(2949.0, 1555.0);
      Complex complex16 = complex14.multiply(complex8);
      Complex complex17 = new Complex((-436.56), 3.141592653589793);
      Complex complex18 = new Complex(2949.0, 2949.0);
      Complex complex19 = complex9.cos();
      Complex complex20 = complex4.tan();
      Complex complex21 = Complex.ZERO;
      Complex complex22 = complex21.add(complex17);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -2,720
      complex20.nthRoot((-2720));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26_dup2()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.ONE.log();
      double double0 = complex0.getArgument();
      Complex complex2 = complex1.I.subtract(complex0);
      Complex complex3 = complex0.I.acos();
      int int0 = complex0.hashCode();
      Complex complex4 = complex1.acos();
      Complex complex5 = complex2.add(complex1);
      int int1 = complex2.hashCode();
      Complex complex6 = complex4.acos();
      Complex complex7 = complex3.tanh();
      Complex complex8 = complex6.negate();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex0.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3070()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      String string0 = complex0.I.toString();
      double double0 = complex0.getReal();
      Object object0 = complex0.readResolve();
      Complex complex1 = complex0.sqrt1z();
      Complex complex2 = complex0.acos();
      Complex complex3 = complex2.add(complex0);
      String string1 = complex0.toString();
      Complex complex4 = Complex.NaN;
      double double1 = complex4.getArgument();
      Complex complex5 = Complex.NaN;
      Complex complex6 = complex5.sqrt1z();
      Complex complex7 = complex4.add(complex6);
      Complex complex8 = complex1.tanh();
      Complex complex9 = Complex.I;
      Complex complex10 = complex8.exp();
      Complex complex11 = complex1.NaN.cosh();
      int int0 = complex5.hashCode();
      Complex complex12 = complex4.atan();
      Complex complex13 = complex0.pow(complex2);
      Complex complex14 = complex10.log();
      Complex complex15 = complex13.tan();
      Complex complex16 = complex15.I.add(complex7);
      double double2 = complex8.getImaginary();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,677
      complex13.nthRoot((-1677));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1221()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = (Complex)complex0.readResolve();
      boolean boolean0 = complex0.equals(complex1);
      Complex complex2 = Complex.ZERO;
      String string0 = complex2.I.toString();
      Complex complex3 = complex2.ZERO.createComplex(1.0, 1.0);
      ComplexField complexField0 = complex2.ONE.getField();
      Complex complex4 = complex0.INF.add(complex2);
      Complex complex5 = complex0.add_original(complex1);
      Complex complex6 = complex3.INF.divide(complex4);
      Complex complex7 = complex1.atan();
      double double0 = complex5.abs();
      Complex complex8 = complex3.add(complex4);
      Complex complex9 = Complex.NaN;
      Complex complex10 = complex9.sqrt();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -576
      complex3.nthRoot((-576));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1262()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.log();
      String string0 = complex0.NaN.toString();
      Complex complex2 = complex0.log();
      String string1 = complex0.toString();
      Complex complex3 = complex0.atan();
      Complex complex4 = complex3.I.asin();
      Complex complex5 = complex2.I.sqrt1z();
      Complex complex6 = complex5.INF.add_original(complex1);
      List<Complex> list0 = complex3.nthRoot(1);
      ComplexField complexField0 = complex1.I.getField();
      Complex complex7 = complex2.pow(complex3);
      Complex complex8 = complex4.ZERO.conjugate();
      double double0 = complex1.getImaginary();
      List<Complex> list1 = complex4.nthRoot(1);
      Complex complex9 = complex7.asin();
      int int0 = complex9.ONE.hashCode();
      Complex complex10 = complex3.pow(complex1);
      Complex complex11 = Complex.ZERO;
      Complex complex12 = complex10.add(complex11);
      Complex complex13 = complex10.INF.log();
      Complex complex14 = complex10.NaN.sqrt1z();
      Complex complex15 = complex1.cosh();
      Complex complex16 = complex15.sin();
      Complex complex17 = complex9.exp();
      Complex complex18 = complex17.I.divide(complex1);
      double double1 = complex2.getReal();
      Complex complex19 = complex13.sqrt1z();
      Complex complex20 = complex19.I.cos();
      Complex complex21 = complex13.multiply((double) 1);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -925,699,923
      complex9.nthRoot((-925699923));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup4()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      Complex complex1 = complex0.INF.exp();
      Complex complex2 = complex0.ZERO.sqrt();
      Complex complex3 = complex1.I.add(complex0);
      Complex complex4 = complex3.ZERO.asin();
      double double0 = complex0.NaN.abs();
      Complex complex5 = complex1.ZERO.asin();
      Complex complex6 = complex0.pow(complex2);
      Complex complex7 = complex6.INF.cos();
      Complex complex8 = complex6.I.acos();
      Complex complex9 = complex6.ZERO.cosh();
      Complex complex10 = complex9.INF.createComplex(90.78636960912, 4827.90418771);
      Complex complex11 = complex9.INF.cosh();
      double double1 = complex0.getImaginary();
      Complex complex12 = complex2.asin();
      Complex complex13 = complex12.ZERO.sqrt1z();
      Complex complex14 = complex1.pow(complex2);
      Complex complex15 = complex14.ONE.tanh();
      Complex complex16 = complex14.tanh();
      Object object0 = complex2.NaN.readResolve();
      ComplexField complexField0 = complex16.ZERO.getField();
      Complex complex17 = complex2.NaN.tan();
      Complex complex18 = complex14.pow(complex1);
      Complex complex19 = complex18.NaN.sqrt1z();
      Complex complex20 = Complex.I;
      Complex complex21 = complex0.add(complex20);
      Complex complex22 = complex14.exp();
      double double2 = complex22.getArgument();
      Complex complex23 = complex6.cosh();
      Complex complex24 = complex2.sqrt1z();
      Complex complex25 = complex20.log();
      Complex complex26 = complex25.cos();
      Complex complex27 = complex22.sinh();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,527
      complex8.nthRoot((-1527));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.I.multiply((-0.1666666567325592));
      double double0 = complex0.getReal();
      Complex complex2 = complex1.ONE.cos();
      Complex complex3 = complex1.NaN.add(complex2);
      Complex complex4 = complex1.multiply(Double.POSITIVE_INFINITY);
      Complex complex5 = complex4.I.subtract(complex0);
      Complex complex6 = complex3.conjugate();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -2,874
      complex6.ZERO.nthRoot((-2874));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1224()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ONE.atan();
      Complex complex2 = complex0.acos();
      Complex complex3 = new Complex((-826.5), 8.0E298);
      Complex complex4 = complex3.add_original(complex2);
      Complex complex5 = complex3.tan();
      Complex complex6 = complex3.tan();
      Complex complex7 = Complex.I;
      Complex complex8 = complex2.add(complex7);
      Complex complex9 = Complex.ONE;
      int int0 = complex9.hashCode();
      Complex complex10 = complex6.sinh();
      boolean boolean0 = complex6.isNaN();
      double double0 = complex0.abs();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex3.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup8()  throws Throwable  {
    try {
      Complex complex0 = new Complex((-2877.8), 1.0E-6);
      Complex complex1 = complex0.ONE.exp();
      Complex complex2 = complex1.ZERO.cosh();
      Complex complex3 = complex0.atan();
      Complex complex4 = complex3.add(complex0);
      Complex complex5 = complex2.ONE.tan();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -4,085
      complex0.ONE.nthRoot((-4085));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup9()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.ONE.log();
      Complex complex2 = complex0.log();
      Complex complex3 = complex0.negate();
      Complex complex4 = complex3.NaN.exp();
      Complex complex5 = complex4.NaN.acos();
      Complex complex6 = complex3.ZERO.multiply(complex1);
      Complex complex7 = complex6.add(complex4);
      Complex complex8 = complex6.NaN.multiply(0.0);
      ComplexField complexField0 = complex3.getField();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      complex1.nthRoot(5407);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test404()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      ComplexField complexField0 = complex0.getField();
      Complex complex1 = complex0.INF.exp();
      Complex complex2 = complex1.ZERO.add(complex0);
      Object object0 = complex2.readResolve();
      Complex complex3 = complex0.sin();
      Complex complex4 = complex0.sinh();
      Complex complex5 = complex0.add(complex2);
      int int0 = 8;
      List<Complex> list0 = complex5.nthRoot(8);
      List<Complex> list1 = complex4.nthRoot(136);
      Complex complex6 = complex2.cos();
      Complex complex7 = complex4.conjugate();
      Complex complex8 = complex7.cosh();
      Complex complex9 = Complex.ONE;
      Complex complex10 = complex9.add(complex0);
      int int1 = (-589);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -589
      complex10.nthRoot((-589));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18_dup2()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.NaN.asin();
      Complex complex2 = Complex.ZERO;
      Complex complex3 = complex0.NaN.multiply(complex2);
      Object object0 = complex0.ZERO.readResolve();
      Complex complex4 = complex0.ZERO.multiply((-246.19592484));
      Complex complex5 = complex0.sin();
      Complex complex6 = complex0.multiply(complex5);
      Complex complex7 = complex6.cos();
      Complex complex8 = complex5.NaN.pow(complex1);
      Complex complex9 = complex1.acos();
      Complex complex10 = complex0.add(complex9);
      Complex complex11 = complex3.exp();
      Complex complex12 = complex10.NaN.multiply(1100.5531);
      double double0 = complex3.INF.abs();
      Complex complex13 = complex10.INF.atan();
      Complex complex14 = complex10.ZERO.negate();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex2.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6302()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.acos();
      Complex complex2 = complex0.INF.tanh();
      ComplexField complexField0 = complex0.getField();
      Complex complex3 = complex1.subtract(complex0);
      Complex complex4 = complex3.ONE.subtract(complex0);
      Complex complex5 = complex3.sqrt();
      Complex complex6 = complex5.ONE.cosh();
      Complex complex7 = complex0.sqrt1z();
      double double0 = complex7.abs();
      Complex complex8 = complex0.I.cosh();
      Complex complex9 = complex7.NaN.atan();
      Complex complex10 = complex9.ONE.multiply((-680.312));
      Complex complex11 = complex8.ZERO.pow(complex4);
      Complex complex12 = complex4.tan();
      String string0 = complex4.toString();
      double double1 = complex8.getImaginary();
      boolean boolean0 = complex5.isInfinite();
      Complex complex13 = complex0.add(complex7);
      Object object0 = new Object();
      Complex complex14 = complex7.divide(complex11);
      Complex complex15 = complex2.divide(complex11);
      Complex complex16 = Complex.ZERO;
      boolean boolean1 = complex16.equals(complex3);
      Complex complex17 = Complex.INF;
      Complex complex18 = complex17.tan();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex18.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3212()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = complex0.I.acos();
      int int0 = complex1.INF.hashCode();
      boolean boolean0 = complex0.isNaN();
      Complex complex2 = complex0.asin();
      Complex complex3 = complex2.ZERO.sqrt1z();
      Complex complex4 = complex3.ONE.log();
      Complex complex5 = Complex.I;
      Complex complex6 = complex4.I.add(complex5);
      Complex complex7 = complex0.createComplex(2181.66713687, 2181.66713687);
      Complex complex8 = complex2.ZERO.add(complex1);
      Object object0 = complex2.NaN.readResolve();
      Complex complex9 = complex3.I.multiply(complex3);
      Complex complex10 = complex3.atan();
      Complex complex11 = complex10.ONE.multiply(complex9);
      ComplexField complexField0 = complex11.getField();
      Complex complex12 = ((Complex) object0).ZERO.cos();
      Complex complex13 = complex1.I.conjugate();
      Object object1 = complex7.readResolve();
      Complex complex14 = Complex.ZERO;
      Complex complex15 = complex13.multiply(complex14);
      Complex complex16 = complex8.cos();
      Complex complex17 = complex2.asin();
      double double0 = complex10.getArgument();
      Object object2 = complex2.readResolve();
      Complex complex18 = Complex.ONE;
      boolean boolean1 = complex15.equals(complex18);
      Complex complex19 = complex1.tanh();
      Complex complex20 = complex8.acos();
      Complex complex21 = Complex.I;
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,418
      complex10.nthRoot((-1418));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2801()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      int int0 = complex0.hashCode();
      boolean boolean0 = complex0.isNaN();
      Complex complex1 = complex0.asin();
      Complex complex2 = complex1.sqrt1z();
      Complex complex3 = complex2.log();
      Complex complex4 = Complex.I;
      Complex complex5 = complex4.add(complex0);
      Complex complex6 = complex5.createComplex(2.0, 2570.222272);
      Complex complex7 = complex0.ZERO.cos();
      Complex complex8 = complex4.add(complex1);
      Object object0 = complex6.readResolve();
      Complex complex9 = complex1.multiply(complex2);
      Complex complex10 = complex2.atan();
      Complex complex11 = complex6.multiply(complex5);
      ComplexField complexField0 = complex0.getField();
      Complex complex12 = complex3.cos();
      Complex complex13 = complex4.conjugate();
      Object object1 = complex13.readResolve();
      Complex complex14 = Complex.ZERO;
      Complex complex15 = complex4.multiply(complex3);
      Complex complex16 = complex9.cos();
      Complex complex17 = complex3.asin();
      Complex complex18 = Complex.INF;
      double double0 = complex18.getArgument();
      Object object2 = complex8.readResolve();
      boolean boolean1 = complex10.equals(complex15);
      Complex complex19 = complex0.tanh();
      Complex complex20 = complex1.acos();
      Complex complex21 = Complex.I;
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -806
      complex3.nthRoot((-806));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      String string0 = complex0.NaN.toString();
      Complex complex1 = complex0.ZERO.sin();
      Complex complex2 = complex0.ONE.conjugate();
      Complex complex3 = complex2.I.multiply(complex0);
      Complex complex4 = complex3.INF.sqrt();
      Complex complex5 = complex1.NaN.add_original(complex0);
      Complex complex6 = complex5.ZERO.pow(complex2);
      Complex complex7 = complex6.conjugate();
      Complex complex8 = complex7.ZERO.conjugate();
      Complex complex9 = complex0.ONE.createComplex((-455), 0.0);
      Complex complex10 = complex0.add(complex1);
      Complex complex11 = complex0.exp();
      Complex complex12 = complex11.I.divide(complex9);
      Complex complex13 = complex12.ZERO.sinh();
      Object object0 = complex11.I.readResolve();
      double double0 = complex11.INF.abs();
      Complex complex14 = complex0.ZERO.negate();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -455
      complex0.nthRoot((-455));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup4()  throws Throwable  {
    try {
      double double0 = 589.790513614099;
      Complex complex0 = new Complex(589.790513614099, (-2552.0));
      Complex complex1 = Complex.INF;
      Complex complex2 = complex0.add(complex1);
      Complex complex3 = complex1.log();
      Complex complex4 = complex3.ZERO.log();
      int int0 = 0;
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex4.I.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2247()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      boolean boolean0 = complex0.isNaN();
      Complex complex1 = complex0.add(complex0);
      Complex complex2 = complex0.add_original(complex1);
      Complex complex3 = complex2.cos();
      Complex complex4 = complex0.atan();
      String string0 = complex1.toString();
      Object object0 = complex0.readResolve();
      Complex complex5 = complex1.add(complex2);
      Complex complex6 = complex5.INF.multiply(complex1);
      Complex complex7 = Complex.INF;
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex2.add_original((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test50()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = new Complex(0.0, 0.0);
      Complex complex2 = complex1.ZERO.sqrt1z();
      Complex complex3 = complex0.pow(complex1);
      Complex complex4 = complex1.tan();
      Complex complex5 = complex4.ONE.exp();
      ComplexField complexField0 = complex4.getField();
      Complex complex6 = complex0.NaN.multiply(4706.0);
      Complex complex7 = complex6.I.pow(complex1);
      Complex complex8 = complex1.multiply((-2561.9415996257744));
      Complex complex9 = complex8.ZERO.add(complex1);
      Complex complex10 = complex0.tan();
      Complex complex11 = complex2.INF.tan();
      Complex complex12 = complex3.sqrt();
      Complex complex13 = complex2.cosh();
      Complex complex14 = complex13.NaN.add(complex10);
      Complex complex15 = complex1.cosh();
      Complex complex16 = complex1.asin();
      boolean boolean0 = complex11.isNaN();
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex3.multiply((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1189()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = Complex.INF;
      Complex complex2 = complex0.add_original(complex1);
      Complex complex3 = complex0.subtract(complex1);
      Complex complex4 = complex3.I.add(complex2);
      double double0 = complex2.getReal();
      Complex complex5 = complex2.NaN.tan();
      Complex complex6 = complex5.I.log();
      Complex complex7 = complex1.I.asin();
      boolean boolean0 = complex1.isNaN();
      Complex complex8 = complex2.cosh();
      int int0 = 0;
      Complex complex9 = complex7.ZERO.tanh();
      Complex complex10 = complex4.ONE.multiply((double) 0);
      Complex complex11 = complex9.I.atan();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: 0
      complex1.nthRoot(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup2()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      Complex complex1 = complex0.NaN.negate();
      Object object0 = complex1.ZERO.readResolve();
      double double0 = (-3242.1872176);
      Complex complex2 = complex0.INF.sinh();
      Complex complex3 = complex2.multiply(complex1);
      double double1 = complex1.abs();
      Complex complex4 = complex1.I.createComplex(1.0, (-3242.1872176));
      Complex complex5 = complex4.ONE.log();
      String string0 = complex5.ONE.toString();
      Complex complex6 = complex4.sin();
      Complex complex7 = complex0.sqrt1z();
      Object object1 = complex7.readResolve();
      Complex complex8 = complex7.sqrt();
      Complex complex9 = complex1.acos();
      Complex complex10 = complex9.ZERO.tan();
      Complex complex11 = complex9.NaN.add(complex6);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1
      complex11.ZERO.nthRoot((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1711_dup1()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.INF.asin();
      ComplexField complexField0 = complex0.getField();
      Complex complex2 = complex0.add(complex1);
      Complex complex3 = Complex.ONE;
      Complex complex4 = complex1.createComplex((-1491.0), 1.3818891261280037);
      double double0 = complex0.abs();
      Complex complex5 = complex2.createComplex(1.3818891261280037, 0.5829285067152981);
      Complex complex6 = complex3.sin();
      Complex complex7 = Complex.ZERO;
      double double1 = complex0.getReal();
      double double2 = complex7.getReal();
      Complex complex8 = Complex.NaN;
      Complex complex9 = complex8.atan();
      boolean boolean0 = complex5.isNaN();
      Complex complex10 = complex0.pow(complex5);
      // Declared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      complex1.pow((Complex) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40()  throws Throwable  {
    try {
      Complex complex0 = Complex.NaN;
      Complex complex1 = complex0.NaN.atan();
      Complex complex2 = complex0.ONE.cosh();
      Complex complex3 = Complex.I;
      Complex complex4 = complex0.INF.cos();
      Complex complex5 = complex3.add(complex2);
      Complex complex6 = complex4.I.createComplex(0.0, 6.283185307179586);
      Complex complex7 = complex0.add(complex3);
      Complex complex8 = complex7.INF.pow(complex2);
      ComplexField complexField0 = complex7.I.getField();
      Complex complex9 = complex1.exp();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,577
      complex9.ZERO.nthRoot((-1577));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3589()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = new Complex((-1.7976931348623157E308), 6.283185307179586);
      Object object0 = new Object();
      Complex complex2 = Complex.ONE;
      Complex complex3 = complex0.sinh();
      double double0 = complex1.abs();
      Complex complex4 = complex3.log();
      Complex complex5 = complex4.asin();
      Complex complex6 = Complex.ONE;
      Complex complex7 = new Complex(1.7976931348623157E308, 1.1073487273321576);
      Complex complex8 = Complex.NaN;
      Complex complex9 = complex7.add(complex8);
      Complex complex10 = complex5.multiply(complex1);
      Complex complex11 = complex6.multiply(2306.07558359);
      Complex complex12 = complex0.subtract(complex7);
      Complex complex13 = new Complex(1.1073487273321576, 1.7976931348623157E308);
      int int0 = complex7.hashCode();
      Complex complex14 = new Complex(1.7976931348623157E308, 1.7976931348623157E308);
      Complex complex15 = complex5.sin();
      Complex complex16 = complex15.exp();
      Object object1 = complex0.readResolve();
      Complex complex17 = complex11.tan();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex7.asin();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2484()  throws Throwable  {
    try {
      Complex complex0 = Complex.ONE;
      Complex complex1 = new Complex((-1.7976931348623157E308), 6.283185307179586);
      Object object0 = new Object();
      Complex complex2 = Complex.INF;
      Complex complex3 = Complex.ONE;
      Complex complex4 = complex0.sinh();
      double double0 = complex1.abs();
      Complex complex5 = complex4.log();
      Complex complex6 = complex5.asin();
      Complex complex7 = Complex.ONE;
      Complex complex8 = new Complex(1.7976931348623157E308, 1.1073487273321576);
      Complex complex9 = Complex.I;
      Complex complex10 = complex8.add(complex9);
      Complex complex11 = complex6.multiply(complex1);
      double double1 = complex2.getReal();
      Complex complex12 = complex7.multiply(2306.07558359);
      Complex complex13 = complex0.subtract(complex8);
      Complex complex14 = new Complex(1.1073487273321576, 1.7976931348623157E308);
      int int0 = complex8.hashCode();
      Complex complex15 = new Complex(1.7976931348623157E308, 1.7976931348623157E308);
      Complex complex16 = complex6.sin();
      Complex complex17 = complex16.exp();
      Object object1 = complex0.readResolve();
      Complex complex18 = complex12.tan();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      complex8.asin();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test887()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      String string0 = complex0.INF.toString();
      boolean boolean0 = complex0.isInfinite();
      Complex complex1 = complex0.acos();
      int int0 = complex0.hashCode();
      Complex complex2 = complex0.conjugate();
      Complex complex3 = complex1.add(complex2);
      Complex complex4 = complex2.multiply(complex3);
      Complex complex5 = complex1.sqrt1z();
      ComplexField complexField0 = complex2.getField();
      Complex complex6 = complex5.tanh();
      Complex complex7 = complex2.asin();
      Complex complex8 = complex6.add_original(complex7);
      Complex complex9 = Complex.INF;
      Complex complex10 = complex7.ZERO.sinh();
      Complex complex11 = complex9.subtract(complex3);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,702
      complex4.nthRoot((-1702));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test360()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      String string0 = complex0.INF.toString();
      boolean boolean0 = complex0.isInfinite();
      Complex complex1 = complex0.acos();
      int int0 = complex0.hashCode();
      Complex complex2 = complex0.conjugate();
      Complex complex3 = complex1.add(complex2);
      Complex complex4 = complex2.multiply(complex3);
      Complex complex5 = complex1.sqrt1z();
      ComplexField complexField0 = complex2.getField();
      Complex complex6 = complex5.tanh();
      Complex complex7 = complex2.asin();
      Complex complex8 = complex6.add_original(complex7);
      Complex complex9 = Complex.INF;
      Complex complex10 = complex9.subtract(complex3);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,702
      complex4.nthRoot((-1702));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup5()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.log();
      Complex complex2 = complex1.INF.cos();
      Complex complex3 = complex2.ONE.negate();
      Complex complex4 = complex3.INF.multiply(Double.NaN);
      Complex complex5 = complex2.NaN.subtract(complex0);
      Complex complex6 = complex5.I.sinh();
      Complex complex7 = complex6.cos();
      Complex complex8 = complex6.INF.add(complex0);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -3,680
      complex1.INF.nthRoot((-3680));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14_dup2()  throws Throwable  {
    try {
      Complex complex0 = Complex.ZERO;
      Complex complex1 = complex0.INF.sin();
      Complex complex2 = complex1.NaN.sqrt1z();
      Complex complex3 = complex2.I.acos();
      Complex complex4 = complex3.ZERO.subtract(complex1);
      Complex complex5 = complex0.createComplex(0.0, (-122.7043394769));
      Complex complex6 = complex5.INF.tanh();
      Complex complex7 = complex0.multiply(complex5);
      Complex complex8 = complex5.ZERO.subtract(complex1);
      Complex complex9 = complex7.negate();
      double double0 = complex7.abs();
      Complex complex10 = complex5.acos();
      boolean boolean0 = complex2.equals(complex5);
      double double1 = complex7.getArgument();
      Complex complex11 = Complex.NaN;
      Complex complex12 = complex11.INF.asin();
      Complex complex13 = complex6.I.negate();
      Complex complex14 = complex1.add(complex11);
      Complex complex15 = complex14.NaN.exp();
      Complex complex16 = complex15.INF.exp();
      Complex complex17 = complex5.createComplex((-122.7043394769), 2759.184313897);
      String string0 = complex0.toString();
      Complex complex18 = complex12.divide(complex5);
      double double2 = complex11.getReal();
      Complex complex19 = complex6.cosh();
      Complex complex20 = complex14.pow(complex2);
      int int0 = complex18.hashCode();
      Complex complex21 = complex13.I.add_original(complex6);
      double double3 = complex0.abs();
      Object object0 = complex13.readResolve();
      Complex complex22 = complex18.tanh();
      Complex complex23 = complex22.INF.add_original(complex11);
      Complex complex24 = complex8.add(complex3);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,586
      complex5.nthRoot((-1586));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1920()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = complex0.multiply(830.1544429394429);
      Object object0 = complex1.INF.readResolve();
      Complex complex2 = complex0.negate();
      Complex complex3 = complex2.ZERO.asin();
      Complex complex4 = complex2.sqrt1z();
      Complex complex5 = complex4.NaN.multiply(complex0);
      Complex complex6 = complex0.divide(complex3);
      Complex complex7 = complex2.add(complex3);
      Complex complex8 = complex7.atan();
      Complex complex9 = complex2.multiply(complex5);
      String string0 = complex8.toString();
      Complex complex10 = complex7.negate();
      Complex complex11 = complex7.add_original(complex10);
      Complex complex12 = complex3.sinh();
      double double0 = complex1.getImaginary();
      Complex complex13 = complex4.tan();
      Complex complex14 = Complex.NaN;
      Complex complex15 = complex3.multiply(830.1544429394429);
      Complex complex16 = complex11.add(complex3);
      Complex complex17 = complex11.multiply(complex1);
      Complex complex18 = complex3.pow(complex12);
      Complex complex19 = complex16.cos();
      Complex complex20 = complex16.NaN.log();
      Complex complex21 = complex18.I.add_original(complex1);
      String string1 = complex5.toString();
      Complex complex22 = new Complex(830.1544429394429, 2418.27579490033);
      Complex complex23 = complex22.subtract(complex18);
      Object object1 = complex4.readResolve();
      Complex complex24 = complex16.exp();
      Complex complex25 = Complex.INF;
      boolean boolean0 = complex25.isNaN();
      Object object2 = new Object();
      boolean boolean1 = complex4.equals(object2);
      Complex complex26 = complex24.negate();
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,507
      complex13.nthRoot((-1507));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1123()  throws Throwable  {
    try {
      Complex complex0 = Complex.I;
      Complex complex1 = Complex.INF;
      Complex complex2 = complex0.ONE.add(complex1);
      Complex complex3 = complex2.ONE.subtract(complex1);
      Complex complex4 = complex2.I.conjugate();
      Complex complex5 = Complex.ZERO;
      Complex complex6 = complex3.divide(complex2);
      int int0 = complex1.ZERO.hashCode();
      Complex complex7 = complex0.add(complex2);
      Complex complex8 = complex7.atan();
      Complex complex9 = complex0.divide(complex4);
      Complex complex10 = Complex.NaN;
      Complex complex11 = complex7.subtract(complex10);
      Complex complex12 = complex1.INF.atan();
      String string0 = complex9.toString();
      int int1 = (-1744);
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // cannot compute nth root for null or negative n: -1,744
      complex0.nthRoot((-1744));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test535()  throws Throwable  {
    try {
      Complex complex0 = Complex.INF;
      Complex complex1 = complex0.ZERO.sqrt();
      Complex complex2 = complex1.ZERO.createComplex(2346.166873995957, 2346.166873995957);
      Complex complex3 = complex2.ZERO.sqrt();
      Complex complex4 = (Complex)complex3.ONE.readResolve();
      Complex complex5 = complex0.INF.add_original(complex1);
      Complex complex6 = complex4.cosh();
      Complex complex7 = complex5.sinh();
      Complex complex8 = complex2.createComplex((-1400.779209), 2346.166873995957);
      Complex complex9 = new Complex(403.55222488, 0.272019649514069);
      Complex complex10 = complex0.NaN.createComplex(79.5905409301316, (-1400.779209));
      Complex complex11 = complex9.add_original(complex5);
      Complex complex12 = complex2.log();
      double double0 = complex7.abs();
      Complex complex13 = Complex.ZERO;
      Complex complex14 = complex13.add(complex11);
      boolean boolean0 = complex5.isInfinite();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      complex4.nthRoot(2146098411);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}