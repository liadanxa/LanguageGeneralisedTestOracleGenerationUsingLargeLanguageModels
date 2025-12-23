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

public class PassingTests {

public void test15421()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[2] = (-3222.294379211836);
      double double0 = Double.POSITIVE_INFINITY;
      doubleArray0[3] = Double.POSITIVE_INFINITY;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction4 = polynomialFunction0.negate();
      BrentSolver brentSolver2 = new BrentSolver(polynomialFunction4);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction2, (-3222.294379211836), Double.POSITIVE_INFINITY, 1.0E-15);
      PolynomialFunction polynomialFunction5 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction6 = polynomialFunction5.negate();
      BrentSolver brentSolver3 = new BrentSolver();
      PolynomialSplineFunction polynomialSplineFunction0 = null;
      polynomialSplineFunction0 = new PolynomialSplineFunction(doubleArray0, (PolynomialFunction[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4411()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      double double0 = 441.439546525061;
      doubleArray0[2] = 441.439546525061;
      doubleArray0[4] = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver();
      BrentSolver brentSolver1 = new BrentSolver(univariateRealFunction0);
      double double1 = brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-3272.01793746763), 0.0, (-1525.306));
      double double2 = (-4129.0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1.5, initial=-4,129, upper=0
      brentSolver0.solve_original(univariateRealFunction0, 1.5, 0.0, (-4129.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4157()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = 1.0E-15;
      doubleArray0[1] = Double.NaN;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver();
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve(univariateRealFunction0, 1.0E-15, 441.439546525061, 1.3650310341758443);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1.5, initial=874.598, upper=0
      brentSolver1.solve_original(univariateRealFunction0, 1.5, 0.0, 874.59804);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3115()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = 259.08838858;
      doubleArray0[2] = 259.08838858;
      doubleArray0[3] = 441.439546525061;
      doubleArray0[4] = 259.08838858;
      doubleArray0[5] = (-1525.306);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      brentSolver0.functionValue = 3677.497493570201;
      brentSolver0.clearResult();
      BrentSolver brentSolver1 = new BrentSolver(univariateRealFunction0);
      brentSolver1.setAbsoluteAccuracy(441.439546525061);
      double double0 = brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-3272.01793746763), 441.439546525061, (-1464.75729));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=441.44, initial=259.088, upper=-1
      brentSolver1.solve_original(polynomialFunction0, 441.439546525061, (-1.0), 259.08838858);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2260()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[8];
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction3.derivative();
      PolynomialFunction polynomialFunction4 = polynomialFunction1.multiply(polynomialFunction2);
      PolynomialFunction polynomialFunction5 = polynomialFunction1.add(polynomialFunction3);
      double double0 = brentSolver0.solve((-101.05907), 872.33817827, 326.74);
      double double1 = brentSolver0.solve((-3222.294379211836), 461.726133);
      BrentSolver brentSolver1 = new BrentSolver();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=\uFFFD, initial=0, upper=0.5
      brentSolver1.solve_original(polynomialFunction3, Double.NaN, 0.5, 1.0E-6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2219()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = 259.08838858;
      doubleArray0[2] = (-3272.01793746763);
      doubleArray0[3] = 441.439546525061;
      doubleArray0[4] = 0.0;
      doubleArray0[5] = (-1525.306);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      BrentSolver brentSolver1 = new BrentSolver(univariateRealFunction0);
      double double0 = brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-3272.01793746763), 441.439546525061, (-1525.306));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=441.44, initial=-3,272.018, upper=-1
      brentSolver1.solve_original(polynomialFunction0, 441.439546525061, (-1.0), (-3272.01793746763));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2116()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[1] = 259.08838858;
      doubleArray0[2] = (-3272.01793746763);
      doubleArray0[3] = 441.439546525061;
      doubleArray0[4] = 0.0;
      doubleArray0[5] = (-1525.306);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      BrentSolver brentSolver1 = new BrentSolver(univariateRealFunction0);
      double double0 = brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-3272.01793746763), 441.439546525061, (-1464.75729));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=441.44, initial=-3,272.018, upper=-1
      brentSolver1.solve_original(polynomialFunction0, 441.439546525061, (-1.0), (-3272.01793746763));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10671()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction0);
      double double0 = (-2300.9273136263328);
      double double1 = 0.0;
      double double2 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399));
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      polynomialFunctionArray0[0] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction0;
      polynomialFunctionArray0[1] = polynomialFunction2;
      polynomialFunctionArray0[3] = polynomialFunction2;
      polynomialFunctionArray0[4] = polynomialFunction0;
      polynomialFunctionArray0[5] = polynomialFunction0;
      polynomialFunctionArray0[6] = polynomialFunction0;
      polynomialFunctionArray0[7] = polynomialFunction2;
      double double3 = brentSolver0.solve_original(polynomialFunction2, (-2300.9273136263328), 1.0E-15, (-1.0));
      PolynomialSplineFunction polynomialSplineFunction0 = null;
      polynomialSplineFunction0 = new PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29890()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(univariateRealFunction0);
      double double0 = 0.0;
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-3115.246896380987), 443.606, 0.0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.polynomialDerivative();
      UnivariateRealFunction univariateRealFunction1 = polynomialFunction0.derivative();
      double double2 = brentSolver0.solve((-3115.246896380987), 0.0, (-8.82879093050122E-4));
      double double3 = brentSolver0.solve((-1184.420136655206), 443.606);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=443.606, initial=441.44, upper=-3,115.247
      brentSolver0.solve_original(univariateRealFunction0, 443.606, (-3115.246896380987), 441.439546525061);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25817()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(univariateRealFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-3115.246896380987), 443.606, 0.0);
      double double1 = brentSolver0.solve((-3115.246896380987), 0.0, (-8.82879093050122E-4));
      double double2 = brentSolver0.solve((-1184.420136655206), 443.606);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=443.606, initial=441.44, upper=-3,115.247
      brentSolver0.solve_original(univariateRealFunction0, 443.606, (-3115.246896380987), 441.439546525061);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7356()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[3] = 441.439546525061;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-1894.9049), 1.0, (-1.8658300300107136E-12));
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      double double1 = polynomialFunction3.value(1.0);
      double double2 = brentSolver0.solve((-1.8658300300107136E-12), 3471.956054580101, 0.8546973571015144);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1,873.88, initial=2,697.793, upper=0.855
      brentSolver0.solve_original(polynomialFunction0, 1873.87965373, 0.8546973571015144, 2697.792917907);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6204()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[1] = 2974.45;
      doubleArray0[2] = (-1.0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = polynomialFunction1.polynomialDerivative();
      PolynomialFunction polynomialFunction4 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction5 = polynomialFunction4.add(polynomialFunction2);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction5);
      double double0 = brentSolver1.solve(1.5, Double.POSITIVE_INFINITY, 2974.45);
      double double1 = brentSolver1.solve((-1.0), 2974.45);
      double double2 = (-783.6);
      double double3 = brentSolver1.solve((UnivariateRealFunction) polynomialFunction5, 1.5, 2974.45, 1401.7774482978527);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=2,648.662, initial=2,974.45, upper=\uFFFD
      brentSolver1.solve_original(polynomialFunction1, 2648.661732, Double.NaN, 2974.45);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1361()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      double double0 = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(univariateRealFunction0);
      double double1 = brentSolver0.solve(0.0, 3100.38, 0.31606348069585694);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction4 = new PolynomialFunction(doubleArray0);
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[0];
      PolynomialSplineFunction polynomialSplineFunction0 = null;
      polynomialSplineFunction0 = new PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15794()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[7];
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction2.derivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction2.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = new PolynomialFunction(doubleArray0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-1.0), 46.4527446);
      // Declared exception: org.apache.commons.math.MathRuntimeException$5
      // no result available
      brentSolver0.checkResultComputed();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15336()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.result = (-430.8842);
      double[] doubleArray0 = new double[7];
      double double0 = 46.4527446;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction2.derivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction2.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = new PolynomialFunction(doubleArray0);
      double double1 = 124.3422662275;
      double double2 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-1.0), 46.4527446);
      // Declared exception: org.apache.commons.math.MathRuntimeException$5
      // no result available
      brentSolver0.checkResultComputed();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10098()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[7];
      double double0 = 46.4527446;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction2.derivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction2.subtract(polynomialFunction0);
      PolynomialFunction polynomialFunction4 = new PolynomialFunction(doubleArray0);
      double double1 = 124.3422662275;
      double double2 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-1.0), 46.4527446);
      // Declared exception: org.apache.commons.math.MathRuntimeException$5
      // no result available
      brentSolver0.checkResultComputed();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1250()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 2864.20385;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      double[] doubleArray1 = new double[6];
      doubleArray1[0] = 638.8;
      doubleArray1[1] = 2864.20385;
      doubleArray1[2] = 638.8;
      doubleArray1[3] = 41.4391;
      doubleArray1[4] = 638.8;
      doubleArray1[5] = 2864.20385;
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray1);
      double double0 = brentSolver0.solve(univariateRealFunction0, 41.4391, 2864.20385);
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[0];
      PolynomialSplineFunction polynomialSplineFunction0 = null;
      polynomialSplineFunction0 = new PolynomialSplineFunction(doubleArray1, polynomialFunctionArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38088()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 1.5;
      doubleArray0[1] = (-1.0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver1 = new BrentSolver();
      double double0 = brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-1.0), 1.5);
      double double1 = brentSolver0.functionValueAccuracy;
      brentSolver1.setFunctionValueAccuracy(1.0);
      double double2 = brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-2033.51183928), 1.0);
      BrentSolver brentSolver2 = new BrentSolver();
      double double3 = brentSolver2.solve((UnivariateRealFunction) polynomialFunction0, (-101.2245173), 1.5);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-1, initial=1, upper=-1,419.568
      brentSolver2.solve_original(polynomialFunction0, (-1.0), (-1419.5684809292534), 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37881()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[4] = 0.0;
      doubleArray0[2] = Double.NaN;
      doubleArray0[3] = (-2250.50750843008);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((-2250.50750843008), 5.052089691162109E-4, 0.0);
      brentSolver0.resetRelativeAccuracy();
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 0.0, 5.052089691162109E-4);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0.001, initial=-2,250.508, upper=-2,250.508
      brentSolver0.solve_original(polynomialFunction0, 5.052089691162109E-4, (-2250.50750843008), (-2250.50750843008));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29955()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[4] = 0.0;
      doubleArray0[2] = Double.NaN;
      doubleArray0[3] = (-2250.50750843008);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((-2250.50750843008), 5.052089691162109E-4, 0.0);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 0.0, 5.052089691162109E-4);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0.001, initial=-2,250.508, upper=-2,250.508
      brentSolver0.solve_original(polynomialFunction0, 5.052089691162109E-4, (-2250.50750843008), (-2250.50750843008));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35153()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      doubleArray0[4] = 0.0;
      doubleArray0[2] = Double.NaN;
      doubleArray0[3] = (-2250.50750843008);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((-2250.50750843008), 5.052089691162109E-4, 0.0);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 0.0, 5.052089691162109E-4);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0.001, initial=-2,250.508, upper=-2,250.508
      brentSolver0.solve_original(polynomialFunction0, 5.052089691162109E-4, (-2250.50750843008), (-2250.50750843008));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25006()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      double double0 = (-1.0);
      doubleArray0[1] = (-1.0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver();
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      double double1 = brentSolver1.solve((UnivariateRealFunction) polynomialFunction0, (-3390.68), 3025.87);
      double double2 = 1.0E-15;
      double double3 = brentSolver1.solve_original(polynomialFunction0, (-407.6859), 1.0E-15, (-1.0));
      PolynomialFunctionNewtonForm polynomialFunctionNewtonForm0 = null;
      polynomialFunctionNewtonForm0 = new PolynomialFunctionNewtonForm(doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2392()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 1.0E-14;
      doubleArray0[2] = Double.NaN;
      doubleArray0[3] = (-2250.50750843008);
      doubleArray0[2] = 1.0E-15;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = (PolynomialFunction)polynomialFunction0.derivative();
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-2250.50750843008), 0.0);
      double double1 = 1.5;
      String string0 = polynomialFunction1.toString();
      PolynomialFunction polynomialFunction2 = polynomialFunction1.negate();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1.5, initial=-2,250.508, upper=0
      brentSolver0.solve_original(polynomialFunction1, 1.5, 0.0, (-2250.50750843008));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1184()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 2.0;
      doubleArray0[2] = Double.NaN;
      doubleArray0[3] = (-2250.50750843008);
      doubleArray0[2] = 1.0E-15;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = (PolynomialFunction)polynomialFunction0.derivative();
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-2250.50750843008), 0.0);
      double double1 = 1.5;
      String string0 = polynomialFunction1.toString();
      PolynomialFunction polynomialFunction2 = polynomialFunction1.negate();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1.5, initial=-2,250.508, upper=0
      brentSolver0.solve_original(polynomialFunction1, 1.5, 0.0, (-2250.50750843008));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test50()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = 2.0;
      doubleArray0[2] = Double.NaN;
      doubleArray0[3] = (-2250.50750843008);
      doubleArray0[4] = 1.0E-15;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      double double0 = brentSolver0.solve(univariateRealFunction0, (-2250.50750843008), 0.0);
      double double1 = 1.5;
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1.5, initial=-2,250.508, upper=0
      brentSolver0.solve_original(univariateRealFunction0, 1.5, 0.0, (-2250.50750843008));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27118()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = (-7.918630345009635);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = (-83.3);
      double double1 = (-5.164576194777119E-30);
      double double2 = brentSolver0.solve((-83.3), (-5.164576194777119E-30));
      double double3 = 1922.9912648881;
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=-0, upper=1,922.991
      brentSolver0.solve_original(polynomialFunction0, 5.024052990537879E-10, 1922.9912648881, (-5.164576194777119E-30));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26705()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[4];
      doubleArray0[2] = (-7.918630345009635);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = (-5.164576194777119E-30);
      double double1 = brentSolver0.solve((-83.3), (-5.164576194777119E-30));
      double double2 = 1922.9912648881;
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=-0, upper=1,922.991
      brentSolver0.solve_original(polynomialFunction0, 5.024052990537879E-10, 1922.9912648881, (-5.164576194777119E-30));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9839()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 4.644511712164702;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.polynomialDerivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction2.derivative();
      PolynomialFunction polynomialFunction4 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction4);
      double double0 = (-840.4791593696);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction2, (-840.4791593696), 4.644511712164702);
      // Declared exception: org.apache.commons.math.MathRuntimeException$5
      // no result available
      brentSolver0.checkResultComputed();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1354()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      doubleArray0[0] = (-703.6921231213);
      double double0 = Double.NaN;
      doubleArray0[1] = (-703.6921231213);
      doubleArray0[2] = 1308.44;
      doubleArray0[3] = (-5344.40202834);
      doubleArray0[4] = 363.11740906019;
      doubleArray0[5] = 77.404;
      doubleArray0[6] = 542.0;
      doubleArray0[7] = 0.0;
      doubleArray0[8] = 0.0;
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[2];
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      polynomialFunctionArray0[0] = polynomialFunction0;
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction1.derivative();
      polynomialFunctionArray0[1] = polynomialFunction1;
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction1);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-703.6921231213), 363.11740906019, 0.0);
      BrentSolver brentSolver1 = new BrentSolver(univariateRealFunction0);
      double[] doubleArray1 = new double[3];
      doubleArray1[0] = 0.0;
      doubleArray1[1] = (-5344.40202834);
      doubleArray1[2] = 1308.44;
      PolynomialFunctionNewtonForm polynomialFunctionNewtonForm0 = null;
      polynomialFunctionNewtonForm0 = new PolynomialFunctionNewtonForm(doubleArray0, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test276()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      doubleArray0[0] = 1.5;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 1532.691700067;
      doubleArray0[3] = 105.253510308881;
      doubleArray0[4] = Double.NaN;
      doubleArray0[5] = 2.0;
      doubleArray0[6] = 0.5;
      doubleArray0[7] = 1657.164009391;
      doubleArray0[8] = 67.46666713049774;
      PolynomialFunction[] polynomialFunctionArray0 = new PolynomialFunction[8];
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction1);
      polynomialFunctionArray0[0] = polynomialFunction0;
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      polynomialFunctionArray0[1] = polynomialFunction3;
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction1);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction1, (-2930.0089), 1532.691700067);
      double[] doubleArray1 = new double[0];
      PolynomialFunction polynomialFunction4 = null;
      polynomialFunction4 = new PolynomialFunction(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3159()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = 2441.5480262069113;
      doubleArray0[1] = (-2016.156127904);
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (-1050.202495841686);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      String string0 = polynomialFunction0.toString();
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-2893.704365225468), 2441.5480262069113, 1.0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction1);
      // Declared exception: org.apache.commons.math.MaxIterationsExceededException
      // Maximal number of iterations (100) exceeded
      brentSolver0.solve_original(polynomialFunction0, (-2016.156127904), Double.POSITIVE_INFINITY, 2.4001866608170544E-9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1516()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[16];
      doubleArray0[3] = 0.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = 0.0;
      doubleArray0[5] = (-1050.202495841686);
      doubleArray0[6] = 0.5;
      doubleArray0[8] = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      String string0 = polynomialFunction0.toString();
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 0.0, 1.0, 0.5);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction1);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=-899.946, upper=0
      brentSolver0.solve_original(polynomialFunction0, 0.0, 0.0, (-899.9464782));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test103()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[9];
      doubleArray0[0] = 0.5;
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = 0.0;
      doubleArray0[4] = 0.0;
      doubleArray0[5] = (-1050.202495841686);
      double double0 = 0.5;
      doubleArray0[6] = 0.5;
      doubleArray0[7] = (-3062.5);
      doubleArray0[8] = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      String string0 = polynomialFunction0.toString();
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, 0.0, 1.0, 0.5);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction1);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=-899.946, upper=0
      brentSolver0.solve_original(polynomialFunction0, 0.0, 0.0, (-899.9464782));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test963()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = (-7.918630345009635);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(univariateRealFunction0);
      double double0 = 4693.0;
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction1.add(polynomialFunction0);
      double double1 = brentSolver0.solve(univariateRealFunction0, (-1104.4267655933), 0.0, (-493.5402826));
      double[] doubleArray1 = new double[0];
      PolynomialFunction polynomialFunction3 = null;
      polynomialFunction3 = new PolynomialFunction(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20284()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 1.0E-6;
      doubleArray0[1] = 1.0E-6;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((-1.0), 0.24999974999999997, 1.0E-6);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=0, upper=0
      brentSolver0.solve_original(polynomialFunction0, 1.0E-6, 0.0, 1.0E-6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20212()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[5];
      doubleArray0[3] = (-1881.961763690158);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.polynomialDerivative();
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-818.96987969), 0.0, (-1.4067227880332211E-6));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=-1,283.119, upper=1,234.116
      brentSolver1.solve_original(polynomialFunction1, 1.0E-15, 1234.11568144935, (-1283.119204419013));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9936()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 1.0E-6;
      doubleArray0[1] = (-978.607165372);
      doubleArray0[0] = 653.907470163;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-978.607165372), 4176.765264207061, 0.0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=1, initial=0, upper=-978.607
      brentSolver0.solve_original(polynomialFunction0, 1.0, (-978.607165372), 1.0E-6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2358()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 1773.82434582087;
      doubleArray0[1] = 14.374143780363175;
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunctionLagrangeForm0);
      brentSolver0.result = 1773.82434582087;
      brentSolver0.setFunctionValueAccuracy(14.374143780363175);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction1);
      double double0 = (-1256.1173333842976);
      double double1 = brentSolver1.solve((UnivariateRealFunction) polynomialFunctionLagrangeForm0, (-1256.1173333842976), 2103.94180189765, 2.0570019531249955);
      double double2 = 529.5462130548;
      PolynomialFunction polynomialFunction2 = polynomialFunction0.add(polynomialFunction1);
      double double3 = (-1371.416);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0.5, initial=-3,098.378, upper=-3,098.378
      brentSolver0.solve_original(polynomialFunction1, 0.5, (-3098.378), (-3098.378));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test41210()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = 1447.0;
      doubleArray0[1] = 1447.0;
      doubleArray0[2] = 3235.265;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      PolynomialFunction polynomialFunction1 = (PolynomialFunction)polynomialFunction0.derivative();
      brentSolver0.functionValue = 3235.265;
      PolynomialFunction polynomialFunction2 = polynomialFunction0.polynomialDerivative();
      PolynomialFunction polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction0);
      brentSolver0.setFunctionValueAccuracy(1579.4648089295213);
      double double0 = polynomialFunction0.value(1447.0);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-892.535135), 2.5405490591762288E-5);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=6,776,122,230.385, initial=3,235.265, upper=3,235.265
      brentSolver0.solve_original(polynomialFunction1, 6.776122230385E9, 3235.265, 3235.265);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9792_dup1()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 2.0;
      doubleArray0[1] = 449.75969;
      doubleArray0[2] = 2317.3631441;
      doubleArray0[3] = 589.74049;
      double double0 = 98.36108974115393;
      doubleArray0[4] = 98.36108974115393;
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunctionLagrangeForm0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.negate();
      PolynomialFunction polynomialFunction2 = polynomialFunction1.add(polynomialFunction0);
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction4 = polynomialFunction2.multiply(polynomialFunction3);
      String string0 = polynomialFunction3.toString();
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunctionLagrangeForm0);
      double double1 = brentSolver0.solve(0.0, 2317.3631441, 589.74049);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0.002, initial=0, upper=98.361
      brentSolver1.solve_original(polynomialFunctionLagrangeForm0, 0.00207342441256602, 98.36108974115393, 2.4706204620412368E-8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1885()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[9];
      doubleArray0[0] = 1693.0910880183;
      doubleArray0[2] = (-1.0);
      doubleArray0[2] = Double.POSITIVE_INFINITY;
      doubleArray0[3] = (-1438.245);
      doubleArray0[4] = (-1261.24694676256);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver1 = new BrentSolver(univariateRealFunction0);
      double double0 = brentSolver1.functionValueAccuracy;
      double double1 = brentSolver1.solve((-1261.24694676256), 583.1067343094);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-0, initial=-4,567.266, upper=-222
      brentSolver0.solve_original(polynomialFunction0, (-4.809398757453935E-7), (-222.0), (-4567.2664037786));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24257()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[3];
      double double0 = 2.0;
      doubleArray0[1] = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      String string0 = polynomialFunction0.toString();
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-724.0854267464978), 2.0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$5
      // no result available
      brentSolver0.getFunctionValue();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22356()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      doubleArray0[0] = 1264.2952661354434;
      doubleArray0[1] = (-1.0);
      doubleArray0[2] = 1264.2952661354434;
      doubleArray0[3] = (-1.0);
      doubleArray0[4] = 1264.2952661354434;
      double double0 = Double.POSITIVE_INFINITY;
      doubleArray0[5] = Double.POSITIVE_INFINITY;
      doubleArray0[6] = Double.POSITIVE_INFINITY;
      doubleArray0[7] = (-1.0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double1 = (-1.0E-15);
      double double2 = brentSolver0.solve((-2134.90374), 7.040807747660408, (-1.0E-15));
      BrentSolver brentSolver1 = new BrentSolver();
      PolynomialFunctionNewtonForm polynomialFunctionNewtonForm0 = null;
      polynomialFunctionNewtonForm0 = new PolynomialFunctionNewtonForm(doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25475()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[7];
      double double0 = 1737.4;
      doubleArray0[0] = 1737.4;
      doubleArray0[1] = 1102.68959;
      double double1 = (-485.551418193939);
      doubleArray0[2] = (-485.551418193939);
      doubleArray0[3] = Double.NaN;
      doubleArray0[4] = 2808.901;
      doubleArray0[5] = 2614.0297999422;
      doubleArray0[6] = 1808.600083205;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      String string0 = polynomialFunction0.toString();
      double double2 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-485.551418193939), (-2.913582422839982E-15));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$5
      // no result available
      brentSolver0.getFunctionValue();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17352()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      doubleArray0[3] = 0.4872389046958815;
      doubleArray0[4] = (-1509.7887872727342);
      doubleArray0[5] = (-2574.6479071083713);
      double double0 = 1.0E-14;
      doubleArray0[7] = 1.0E-14;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      brentSolver1.setRelativeAccuracy((-1509.7887872727342));
      double double1 = brentSolver1.solve((-1509.7887872727342), 2.2061159488476705E-7);
      double double2 = 1.5;
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=732.509, initial=-1,509.789, upper=0
      brentSolver1.solve_original(polynomialFunction0, 732.5094416608862, 1.0E-14, (-1509.7887872727342));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25776()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[7];
      double double0 = 1737.4;
      doubleArray0[0] = 1737.4;
      doubleArray0[1] = 1102.68959;
      doubleArray0[2] = (-485.551418193939);
      doubleArray0[3] = Double.NaN;
      doubleArray0[4] = 2808.901;
      doubleArray0[5] = 2614.0297999422;
      doubleArray0[6] = 1808.600083205;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      String string0 = polynomialFunction0.toString();
      double double1 = (-2.913582422839982E-15);
      double double2 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-485.551418193939), (-2.913582422839982E-15));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$5
      // no result available
      brentSolver0.getFunctionValue();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2215()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      double double0 = (-4.9274915674343216E-9);
      doubleArray0[0] = (-4.9274915674343216E-9);
      doubleArray0[1] = (-3201.524392787);
      doubleArray0[2] = 2844.84562;
      doubleArray0[3] = 3164.3233848393056;
      double double1 = 1713.796324;
      doubleArray0[4] = 1713.796324;
      double double2 = 3159.4097455360156;
      doubleArray0[5] = 3159.4097455360156;
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunctionLagrangeForm0);
      brentSolver0.functionValue = 551.156167228241;
      double double3 = brentSolver0.solve((UnivariateRealFunction) polynomialFunctionLagrangeForm0, (-3201.524392787), 3159.4097455360156);
      double double4 = 659.48030039;
      double[] doubleArray1 = new double[7];
      doubleArray1[0] = 2844.84562;
      double double5 = brentSolver0.getFunctionValue();
      doubleArray1[1] = 2844.84562;
      doubleArray1[2] = 3164.3233848393056;
      doubleArray1[3] = 551.156167228241;
      doubleArray1[4] = 551.156167228241;
      doubleArray1[5] = 3159.4097455360156;
      doubleArray1[6] = 1713.796324;
      // Declared exception: org.apache.commons.math.MathRuntimeException$4
      // dimension mismatch 6 != 7
      PolynomialFunctionLagrangeForm.verifyInterpolationArray(doubleArray0, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34111()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[2];
      double double0 = 2117.81897978482;
      doubleArray0[0] = 2117.81897978482;
      brentSolver0.setFunctionValueAccuracy(2117.81897978482);
      doubleArray0[1] = (-2516.7588188283);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = (PolynomialFunction)polynomialFunction0.derivative();
      PolynomialFunction polynomialFunction2 = (PolynomialFunction)polynomialFunction1.derivative();
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction1);
      boolean boolean0 = brentSolver1.resultComputed;
      brentSolver0.resultComputed = false;
      double double1 = brentSolver0.solve_original(polynomialFunction0, (-2516.7588188283), 1.3248168815711856, (-537.2622531407));
      brentSolver0.setResult(2117.81897978482, 2.0, 32);
      double double2 = brentSolver1.solve((UnivariateRealFunction) polynomialFunctionLagrangeForm0, (-1216.4255902420687), 77.3659668, 1.5);
      PolynomialFunctionNewtonForm polynomialFunctionNewtonForm0 = null;
      polynomialFunctionNewtonForm0 = new PolynomialFunctionNewtonForm(doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test48927()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[1] = 0.006396054202468804;
      doubleArray0[2] = 0.006396054202468804;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      double double0 = polynomialFunction0.value(1959.258052474);
      double double1 = polynomialFunction0.value(0.006396054202468804);
      PolynomialFunction polynomialFunction1 = (PolynomialFunction)polynomialFunction0.derivative();
      PolynomialFunction polynomialFunction2 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction2);
      PolynomialFunction polynomialFunction4 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver();
      double double2 = polynomialFunction4.value((-1186.3690601));
      PolynomialFunction polynomialFunction5 = polynomialFunction4.polynomialDerivative();
      double double3 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction4, (-1186.3690601), 982.234269757, 0.0);
      PolynomialFunction polynomialFunction6 = (PolynomialFunction)polynomialFunction0.derivative();
      PolynomialFunction polynomialFunction7 = polynomialFunction0.multiply(polynomialFunction1);
      double double4 = (-695.792396);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=-695.792, upper=8,994.676
      brentSolver0.solve_original(polynomialFunction4, 0.0, 8994.676220713392, (-695.792396));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1779()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[9];
      doubleArray0[3] = 0.0;
      doubleArray0[4] = (-1503.2449396276334);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      BrentSolver brentSolver0 = new BrentSolver(univariateRealFunction0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction0);
      double double0 = brentSolver1.solve((-1503.2449396276334), 0.2512140870182291, 0.0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=\u221E, initial=\u221E, upper=0
      brentSolver0.solve_original(univariateRealFunction0, Double.POSITIVE_INFINITY, 5.678420166077558E-6, Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10940()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 1.5;
      doubleArray0[1] = (-1095.0258160374512);
      doubleArray0[2] = (-1095.0258160374512);
      doubleArray0[3] = (-1095.0258160374512);
      doubleArray0[4] = 2.384238882768841E-6;
      doubleArray0[5] = 2.384238882768841E-6;
      doubleArray0[6] = 2.384238882768841E-6;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      double double0 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-1095.0258160374512), 1.5, 2.04867377333162E-5);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=\u221E, upper=1.5
      brentSolver0.solve_original(polynomialFunction0, 2.384238882768841E-6, 1.5, Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test61897()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.setResult((-0.9203033447265616), 1);
      double[] doubleArray0 = new double[15];
      doubleArray0[3] = 1.0E-15;
      doubleArray0[1] = 1.0E-15;
      doubleArray0[3] = (-487.6426175152674);
      doubleArray0[4] = (-487.6426175152674);
      doubleArray0[14] = 1.0E-15;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      boolean boolean0 = brentSolver0.isBracketing(3044.5, (-487.6426175152674), univariateRealFunction0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      BrentSolver brentSolver1 = new BrentSolver(polynomialFunction1);
      double double0 = brentSolver1.solve((-487.6426175152674), Double.POSITIVE_INFINITY, 5.0E-7);
      brentSolver0.resetFunctionValueAccuracy();
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-487.643, initial=0.009, upper=-487.643
      brentSolver0.solve_original(univariateRealFunction0, (-487.6426175152674), (-487.6426175152674), 0.009140891811894659);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29937()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (-1.942158975485625E-16);
      doubleArray0[1] = (-293.27492706403);
      PolynomialFunctionLagrangeForm polynomialFunctionLagrangeForm0 = new PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunctionLagrangeForm0);
      double double0 = brentSolver0.solve((-1.942158975485625E-16), 2.801325064477567E37, 6.470858598960742E7);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.polynomialDerivative();
      String string0 = polynomialFunction1.toString();
      PolynomialFunction polynomialFunction2 = polynomialFunction0.negate();
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      double double1 = polynomialFunction0.value(2.0);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=-293.275, initial=-586.55, upper=2
      brentSolver0.solve_original(polynomialFunction0, (-293.27492706403), 2.0, (-586.54985412806));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3713()  throws Throwable  {
    try {
      BrentSolver brentSolver0 = new BrentSolver();
      brentSolver0.setResult((-0.9203033447265616), 1);
      double[] doubleArray0 = new double[7];
      doubleArray0[3] = 1.0E-15;
      doubleArray0[1] = 1.0E-15;
      doubleArray0[3] = (-487.6426175152674);
      doubleArray0[4] = (-487.6426175152674);
      doubleArray0[5] = 1.0E-15;
      doubleArray0[6] = 1.0E-15;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = (PolynomialFunction)polynomialFunction0.derivative();
      double[] doubleArray1 = new double[7];
      PolynomialFunction polynomialFunction2 = polynomialFunction0.polynomialDerivative();
      doubleArray1[0] = 1.0E-15;
      PolynomialFunction polynomialFunction3 = polynomialFunction2.multiply(polynomialFunction0);
      doubleArray1[3] = 1.0E-15;
      doubleArray1[2] = 0.0;
      String string0 = polynomialFunction0.toString();
      doubleArray1[3] = 1.0E-15;
      PolynomialFunction polynomialFunction4 = polynomialFunction2.negate();
      PolynomialFunction polynomialFunction5 = (PolynomialFunction)polynomialFunction2.derivative();
      double double0 = polynomialFunction1.value(1.0E-15);
      double double1 = brentSolver0.solve_original(polynomialFunction2, 1.0E-15, 1581.8, 1.0E-6);
      PolynomialFunction polynomialFunction6 = polynomialFunction2.multiply(polynomialFunction1);
      double double2 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-177.0), 1.0E-15, (-85.3));
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=0, upper=0
      brentSolver0.solve_original(polynomialFunction6, 1.0E-15, 0.0, 1.0E-15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12255()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[2] = 0.5;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      double double0 = polynomialFunction0.value(0.5);
      BrentSolver brentSolver0 = new BrentSolver(polynomialFunction0);
      double double1 = brentSolver0.solve((UnivariateRealFunction) polynomialFunction0, (-1.0), 1.0E-15);
      // Undeclared exception: org.apache.commons.math.MathRuntimeException$4
      // invalid interval, initial value parameters:  lower=0, initial=0, upper=0.5
      brentSolver0.solve_original(polynomialFunction0, 1.0E-15, 0.5, 1.0E-15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}