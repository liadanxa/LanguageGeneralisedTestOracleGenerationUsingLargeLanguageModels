// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import org.apache.commons.math.analysis.UnivariateRealFunction;
import org.apache.commons.math.analysis.function.Abs;
import org.apache.commons.math.analysis.function.Acos;
import org.apache.commons.math.analysis.function.Acosh;
import org.apache.commons.math.analysis.function.Asin;
import org.apache.commons.math.analysis.function.Asinh;
import org.apache.commons.math.analysis.function.Atan;
import org.apache.commons.math.analysis.function.Atanh;
import org.apache.commons.math.analysis.function.Cbrt;
import org.apache.commons.math.analysis.function.Ceil;
import org.apache.commons.math.analysis.function.Constant;
import org.apache.commons.math.analysis.function.Cos;
import org.apache.commons.math.analysis.function.Cosh;
import org.apache.commons.math.analysis.function.Exp;
import org.apache.commons.math.analysis.function.Expm1;
import org.apache.commons.math.analysis.function.Floor;
import org.apache.commons.math.analysis.function.Gaussian;
import org.apache.commons.math.analysis.function.HarmonicOscillator;
import org.apache.commons.math.analysis.function.Identity;
import org.apache.commons.math.analysis.function.Inverse;
import org.apache.commons.math.analysis.function.Log10;
import org.apache.commons.math.analysis.function.Log1p;
import org.apache.commons.math.analysis.function.Log;
import org.apache.commons.math.analysis.function.Logistic;
import org.apache.commons.math.analysis.function.Logit;
import org.apache.commons.math.analysis.function.Minus;
import org.apache.commons.math.analysis.function.Power;
import org.apache.commons.math.analysis.function.Rint;
import org.apache.commons.math.analysis.function.Sigmoid;
import org.apache.commons.math.analysis.function.Signum;
import org.apache.commons.math.analysis.function.Sin;
import org.apache.commons.math.analysis.function.Sinc;
import org.apache.commons.math.analysis.function.Sinh;
import org.apache.commons.math.analysis.function.Sqrt;
import org.apache.commons.math.analysis.function.Tan;
import org.apache.commons.math.analysis.function.Tanh;
import org.apache.commons.math.analysis.function.Ulp;
import org.apache.commons.math.analysis.polynomials.PolynomialFunction;
import org.apache.commons.math.analysis.polynomials.PolynomialFunctionLagrangeForm;
import org.apache.commons.math.analysis.solvers.AllowedSolution;
import org.apache.commons.math.analysis.solvers.BaseSecantSolver;
import org.apache.commons.math.analysis.solvers.IllinoisSolver;
import org.apache.commons.math.analysis.solvers.PegasusSolver;
import org.apache.commons.math.analysis.solvers.RegulaFalsiSolver;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test10262()  throws Throwable  {
    try {
      int int0 = 1807;
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-190.539313);
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 1.0;
      doubleArray0[6] = (-190.539313);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sigmoid sigmoid0 = new Sigmoid(1.0, (-190.539313));
      UnivariateRealFunction univariateRealFunction0 = sigmoid0.derivative();
      double double0 = regulaFalsiSolver0.solve(1807, (UnivariateRealFunction) sigmoid0, (-190.539313), 1807.0, 1.0);
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [1, -5.25]
      regulaFalsiSolver1.solve(1807, univariateRealFunction0, 1.0, (-5.24985854072999), 1720.61);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10515()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313), (-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-190.539313);
      doubleArray0[4] = (double) 1807;
      doubleArray0[3] = 4.794202067457856;
      doubleArray0[6] = (-190.539313);
      doubleArray0[0] = (-190.539313);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(698, (UnivariateRealFunction) polynomialFunction0, (-190.539313), (-1.0), 1550.423349254209);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10338()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313), (-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 4.794202067457856;
      doubleArray0[6] = (-190.539313);
      doubleArray0[0] = (-190.539313);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      PolynomialFunction polynomialFunction3 = new PolynomialFunction(doubleArray0);
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(698, (UnivariateRealFunction) polynomialFunction0, (-190.539313), (-1.0), 1550.423349254209);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9915()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313), (-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-190.539313);
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 4.794202067457856;
      doubleArray0[6] = (-190.539313);
      doubleArray0[0] = (-190.539313);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      double double0 = regulaFalsiSolver0.solve(1722, (UnivariateRealFunction) signum0, (-190.539313), 1807.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(698, (UnivariateRealFunction) polynomialFunction0, (-190.539313), (-1.0), 1550.423349254209);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10701()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313), (-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 1.0;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sigmoid sigmoid0 = new Sigmoid(1.0, 0.0);
      UnivariateRealFunction univariateRealFunction0 = sigmoid0.derivative();
      double double0 = regulaFalsiSolver0.solve(1807, (UnivariateRealFunction) sigmoid0, 0.0, 1807.0, 1.0);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      int int0 = (-1442);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,442) exceeded: evaluations
      regulaFalsiSolver0.solve((-1442), (UnivariateRealFunction) signum0, (double) 1807, (double) 1807, 0.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7468()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1.0471975511965979, 0.75);
      Signum signum0 = new Signum();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double0 = illinoisSolver0.solve_original(598, signum0, (-1.0), 598, 0.04168701738764507, allowedSolution0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sigmoid sigmoid0 = new Sigmoid(1.0471975511965979, 168.7480064465);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      regulaFalsiSolver0.solve(0, (UnivariateRealFunction) sigmoid0, 168.7480064465, 243.35646433333335, 1.2246467991473532E-16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10776()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-166.58712519371824), (-166.58712519371824));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-166.58712519371824);
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 1.0;
      doubleArray0[6] = (-166.58712519371824);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sigmoid sigmoid0 = new Sigmoid(1.0, (-166.58712519371824));
      UnivariateRealFunction univariateRealFunction0 = sigmoid0.derivative();
      double double0 = regulaFalsiSolver0.solve(1807, (UnivariateRealFunction) sigmoid0, (-166.58712519371824), 1807.0, 1.0);
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,442) exceeded: evaluations
      regulaFalsiSolver0.solve((-1442), (UnivariateRealFunction) sigmoid0, 5539.548, 1807.0, 5539.548);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11146()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-190.539313);
      doubleArray0[4] = (double) 1807;
      doubleArray0[6] = (-190.539313);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sigmoid sigmoid0 = new Sigmoid(1.0, (-190.539313));
      double double0 = regulaFalsiSolver0.solve(1807, (UnivariateRealFunction) sigmoid0, (-190.539313), 1807.0, 0.0);
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,442) exceeded: evaluations
      regulaFalsiSolver1.solve((-1442), (UnivariateRealFunction) signum0, 1807.0, 1.9571165104035172E-9, 1.9571165104035172E-9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7942()  throws Throwable  {
    try {
      Asinh asinh0 = new Asinh();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-33));
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-33) exceeded: evaluations
      regulaFalsiSolver1.solve((-33), (UnivariateRealFunction) asinh0, (double) 4342, 874.094023872883, (double) (-33));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6884()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313), (-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-190.539313);
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 1.0;
      doubleArray0[6] = (-190.539313);
      doubleArray0[0] = (-190.539313);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(698, (UnivariateRealFunction) polynomialFunction0, (-190.539313), (-1.0), 1550.423349254209);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7112()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313), (-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-190.539313);
      doubleArray0[4] = (double) 1807;
      doubleArray0[6] = (-190.539313);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sigmoid sigmoid0 = new Sigmoid(1.0, (-190.539313));
      double double0 = regulaFalsiSolver0.solve(1807, (UnivariateRealFunction) sigmoid0, (-190.539313), 1807.0, 0.0);
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,442) exceeded: evaluations
      regulaFalsiSolver1.solve((-1442), (UnivariateRealFunction) signum0, 1807.0, 1.9571165104035172E-9, 1.9571165104035172E-9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9498()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1688.1721, 1688.1721);
      Signum signum0 = new Signum();
      double double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      illinoisSolver0.setup(441, signum0, 1.0E-6, 692.31353, 415.3920453519788);
      double double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      PegasusSolver pegasusSolver0 = new PegasusSolver(441, (-1829.0), 1.0);
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double2 = pegasusSolver0.solve(4487512, (UnivariateRealFunction) signum0, (-1829.0), (double) 4487512, 1.0E-6, allowedSolution0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [2,242,841.5, 2,608.506]
      regulaFalsiSolver0.solve(441, (UnivariateRealFunction) signum0, 2242841.5, 2608.506, 1.0E-6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8320()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-166.58712519371824), (-166.58712519371824));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-166.58712519371824);
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 1.0;
      doubleArray0[6] = (-166.58712519371824);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sigmoid sigmoid0 = new Sigmoid(1.0, (-166.58712519371824));
      UnivariateRealFunction univariateRealFunction0 = sigmoid0.derivative();
      double double0 = regulaFalsiSolver0.solve(1807, (UnivariateRealFunction) sigmoid0, (-166.58712519371824), 1807.0, 1.0);
      double double1 = (-1.0);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      int int0 = (-1442);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,442) exceeded: evaluations
      regulaFalsiSolver0.solve((-1442), (UnivariateRealFunction) signum0, (double) 1807, (double) 1807, (-1.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7914()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1688.1721, 1688.1721);
      Signum signum0 = new Signum();
      double double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      double double1 = illinoisSolver0.solve(441, (UnivariateRealFunction) signum0, (-561.0), 692.31353, 692.31353);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(1.0E-6, 441, 441);
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      regulaFalsiSolver0.setup((-493), signum0, 1.0E-6, (-493), 1.0E-6);
      double double2 = regulaFalsiSolver0.solve(441, (UnivariateRealFunction) signum0, (-561.0), 1688.1721, 1688.1721, allowedSolution0);
      int int0 = 5670062;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [1,688.172, 1,688.172]
      regulaFalsiSolver0.solve(1698758287, (UnivariateRealFunction) signum0, 1688.1721, 1688.1721, 1.8928708271816403, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6747()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1688.1721, 1688.1721);
      Signum signum0 = new Signum();
      double double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      double double1 = illinoisSolver0.solve(441, (UnivariateRealFunction) signum0, (-561.0), 692.31353, 692.31353);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(1.0E-6, 441, 441);
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      regulaFalsiSolver0.setup((-493), signum0, 1.0E-6, (-493), 1.0E-6);
      double double2 = regulaFalsiSolver0.solve(441, (UnivariateRealFunction) signum0, (-561.0), 259.3945, 259.3945, allowedSolution0);
      int int0 = 5670062;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [1,688.172, 1,688.172]
      regulaFalsiSolver0.solve(1698758287, (UnivariateRealFunction) signum0, 1688.1721, 1688.1721, 1.8928708271816403, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6413()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313), (-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-190.539313);
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 1.0;
      doubleArray0[6] = (-190.539313);
      doubleArray0[0] = (-190.539313);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.polynomialDerivative();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [1,807, 822.305]
      regulaFalsiSolver0.solve(698, (UnivariateRealFunction) polynomialFunction2, (double) 1807, 822.304594, (-190.539313));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5120()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313), (-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-190.539313);
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 1.0;
      doubleArray0[6] = (-190.539313);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sigmoid sigmoid0 = new Sigmoid(1.0, (-190.539313));
      double double0 = regulaFalsiSolver0.solve(1807, (UnivariateRealFunction) sigmoid0, (-190.539313), 1807.0, 1.0);
      double double1 = (-1.0);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      int int0 = (-1442);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,442) exceeded: evaluations
      regulaFalsiSolver0.solve((-1442), (UnivariateRealFunction) signum0, (double) 1807, (double) 1807, (-1.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4051()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1688.1721, 1688.1721);
      Signum signum0 = new Signum();
      double double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      double double1 = illinoisSolver0.solve(441, (UnivariateRealFunction) signum0, (-561.0), 692.31353, 692.31353);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(1.0E-6, 441, 441);
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double2 = regulaFalsiSolver0.solve(441, (UnivariateRealFunction) signum0, (-561.0), 259.3945, 259.3945, allowedSolution0);
      double double3 = illinoisSolver0.doSolve();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [259.394, 0]
      regulaFalsiSolver0.solve(5670062, (UnivariateRealFunction) signum0, 259.3945, 2.324997920421084E-6, 1461.6718357);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3754()  throws Throwable  {
    try {
      Cbrt cbrt0 = new Cbrt();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = regulaFalsiSolver0.solve(495, (UnivariateRealFunction) cbrt0, 3306.221636532, 0.0, 3617.2);
      Sqrt sqrt0 = new Sqrt();
      int int0 = regulaFalsiSolver0.getEvaluations();
      regulaFalsiSolver0.incrementEvaluationCount();
      int int1 = regulaFalsiSolver0.getMaxEvaluations();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-429,496,730) exceeded: evaluations
      regulaFalsiSolver0.solve((-429496730), (UnivariateRealFunction) sqrt0, 3306.221636532, 358.533283, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3562()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = (-1185.3166643);
      doubleArray0[1] = (-3187.902700427);
      doubleArray0[2] = (-1.7168146928204135);
      doubleArray0[3] = 0.5;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(0.5, (-1185.3166643), (-1.7168146928204135));
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      PegasusSolver pegasusSolver0 = new PegasusSolver((-0.16624882440418567), (-1010.0), 0.5);
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1);
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [-3,187.903, -3,013.855], values: [-16,206,173,022.656, -13,693,892,471.556]
      regulaFalsiSolver0.solve(410, (UnivariateRealFunction) polynomialFunction1, (-3187.902700427), (-3013.8547893), 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3088()  throws Throwable  {
    try {
      Cbrt cbrt0 = new Cbrt();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = regulaFalsiSolver0.solve(495, (UnivariateRealFunction) cbrt0, 3306.221636532, 0.0, 3617.2);
      int int0 = regulaFalsiSolver0.getEvaluations();
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) (-429496730);
      doubleArray0[1] = 0.0;
      doubleArray0[2] = 0.0;
      doubleArray0[3] = (double) 495;
      doubleArray0[4] = 3306.221636532;
      doubleArray0[5] = 0.0;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      PolynomialFunction polynomialFunction1 = polynomialFunction0.multiply(polynomialFunction0);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [495, 0]
      regulaFalsiSolver0.solve(495, (UnivariateRealFunction) polynomialFunction0, (double) 495, 8.430154663819131E-5, 9.5855188636432E-4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2116()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-190.539313), (-190.539313));
      Signum signum0 = new Signum();
      double[] doubleArray0 = new double[8];
      doubleArray0[0] = (double) 1807;
      doubleArray0[1] = (double) 1807;
      doubleArray0[2] = (double) 1807;
      doubleArray0[3] = (-190.539313);
      doubleArray0[4] = (double) 1807;
      doubleArray0[5] = 1.0;
      doubleArray0[6] = (-190.539313);
      doubleArray0[0] = (-190.539313);
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      PolynomialFunction polynomialFunction1 = new PolynomialFunction(doubleArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(698, (UnivariateRealFunction) polynomialFunction0, (-190.539313), (-1.0), 1550.423349254209);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
    try {
      double double0 = 0.0;
      PegasusSolver pegasusSolver0 = new PegasusSolver(0.0, 0.0, 0.0);
      int int0 = 2389;
      int int1 = 13;
      Cos cos0 = new Cos();
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [-307.56, 13], values: [0.95, 0.907]
      pegasusSolver0.solve(13, (UnivariateRealFunction) cos0, (-307.56), (double) 13);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(1819.6, 1819.6, 1819.6);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      regulaFalsiSolver0.solve((-1564), (UnivariateRealFunction) null, 1819.6, 0.0, 0.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      PegasusSolver pegasusSolver0 = new PegasusSolver(1688.1721, 1688.1721);
      int int0 = 0;
      Asinh asinh0 = new Asinh();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      pegasusSolver0.solve(0, (UnivariateRealFunction) asinh0, (double) 0, 2028.30772637, 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2475()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      Asinh asinh0 = new Asinh();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [2, 2]
      illinoisSolver0.solve(2, (UnivariateRealFunction) asinh0, (double) 2, (double) 2, (double) 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4689()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = (-3958.4085483207164);
      double double1 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-3958.4085483207164), 1.0E-6, allowedSolution0);
      double double2 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      Ulp ulp0 = new Ulp();
      Logit logit0 = new Logit((-3958.4085483207164), 8388607);
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      int int0 = 404350951;
      double double3 = regulaFalsiSolver0.solve(404350951, (UnivariateRealFunction) atan0, (-171.4), (double) 404350951, allowedSolution1);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      AllowedSolution allowedSolution2 = AllowedSolution.RIGHT_SIDE;
      double double4 = 3897.010460959;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [2,475.773, -2,261]
      regulaFalsiSolver1.solve(8388607, (UnivariateRealFunction) logit0, 2475.77259853, (-2261.0), 3897.010460959, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4451()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-3958.4085483207164), 1.0E-6, allowedSolution0);
      int int0 = (-1517);
      double double1 = regulaFalsiSolver0.computeObjectiveValue((-1517));
      double double2 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, (double) (-1517), 31720.0, allowedSolution0);
      double double3 = regulaFalsiSolver0.computeObjectiveValue(31720.0);
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      int int1 = (-2138345419);
      Ulp ulp0 = new Ulp();
      double double4 = (-0.002519404894725258);
      AllowedSolution allowedSolution1 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,517) exceeded: evaluations
      regulaFalsiSolver1.solve((-1517), (UnivariateRealFunction) atan0, 7.047998871606608E-25, 1.0E-6, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3829()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-3958.4085483207164), 1.0E-6, allowedSolution0);
      double double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      Ulp ulp0 = new Ulp();
      Logit logit0 = new Logit((-3958.4085483207164), 8388607);
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      int int0 = 404350951;
      double double2 = regulaFalsiSolver0.solve(404350951, (UnivariateRealFunction) atan0, (-171.4), (double) 404350951, allowedSolution1);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      AllowedSolution allowedSolution2 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [2,475.773, -2,261]
      regulaFalsiSolver1.solve(8388607, (UnivariateRealFunction) logit0, 2475.77259853, (-2261.0), 3897.010460959, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3996()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      int int0 = 8388607;
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) sin0, 1549.5039148, 1836.0, allowedSolution0);
      Atan atan0 = new Atan();
      int int1 = regulaFalsiSolver0.getMaxEvaluations();
      double double1 = 1.0E-6;
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -1]
      regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, 1.0E-6, (-1.0), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3884()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      int int0 = 8388607;
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) sin0, 1549.5039148, 1836.0, allowedSolution0);
      Atan atan0 = new Atan();
      int int1 = regulaFalsiSolver0.getMaxEvaluations();
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      int int2 = regulaFalsiSolver0.getMaxEvaluations();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -1]
      regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, 1.0E-6, (-1.0), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3830()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      int int0 = 8388607;
      Sin sin0 = new Sin();
      double double0 = 1549.5039148;
      double double1 = 1836.0;
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double2 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) sin0, 1549.5039148, 1836.0, allowedSolution0);
      Atan atan0 = new Atan();
      int int1 = regulaFalsiSolver0.getMaxEvaluations();
      double double3 = 1.0E-6;
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -1]
      regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, 1.0E-6, (-1.0), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3711()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) sin0, 1549.5039148, 1836.0, allowedSolution0);
      Atan atan0 = new Atan();
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      double double1 = 1.0E-6;
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -1]
      regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, 1.0E-6, (-1.0), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3477()  throws Throwable  {
    try {
      double double0 = (-1.0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      int int0 = 8388607;
      Sin sin0 = new Sin();
      double double1 = 1836.0;
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double2 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) sin0, 1549.5039148, 1836.0, allowedSolution0);
      Atan atan0 = new Atan();
      int int1 = regulaFalsiSolver0.getMaxEvaluations();
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -1]
      regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, 1.0E-6, (-1.0), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3259()  throws Throwable  {
    try {
      double double0 = (-1.0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      int int0 = 8388607;
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double1 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) sin0, 1549.5039148, 1836.0, allowedSolution0);
      Atan atan0 = new Atan();
      int int1 = regulaFalsiSolver0.getMaxEvaluations();
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -1]
      regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, 1.0E-6, (-1.0), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4933()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0), (-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (288) exceeded: evaluations
      regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4306()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double0 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution0);
      Rint rint0 = new Rint();
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      double double1 = regulaFalsiSolver0.doSolve();
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [2,836.62, 1,185]
      regulaFalsiSolver0.solve(1185, (UnivariateRealFunction) rint0, 2836.6197232965, (double) 1185, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5134()  throws Throwable  {
    try {
      double double0 = (-1.0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double1 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-3958.4085483207164), 1.0E-6, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [0, 1,836], values: [0, 1.57]
      regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, 1.0E-6, 1836.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3922()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2638()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      int int0 = 8388607;
      Atan atan0 = new Atan();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-3958.4085483207164), 1.0E-6, allowedSolution0);
      int int1 = (-1517);
      double double1 = regulaFalsiSolver0.computeObjectiveValue((-1517));
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      int int2 = (-2138345419);
      Ulp ulp0 = new Ulp();
      double double2 = (-0.002519404894725258);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-2,138,345,419) exceeded: evaluations
      regulaFalsiSolver1.solve((-2138345419), (UnivariateRealFunction) ulp0, (-0.002519404894725258), (-62.47011), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2453()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) sin0, 1549.5039148, 1836.0, allowedSolution0);
      Atan atan0 = new Atan();
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -1]
      regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, 1.0E-6, (-1.0), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1835()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      int int0 = 8388607;
      Atan atan0 = new Atan();
      PegasusSolver pegasusSolver0 = new PegasusSolver();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double0 = pegasusSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-1.0), (double) 8388607, allowedSolution0);
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-933) exceeded: evaluations
      regulaFalsiSolver0.solve((-933), (UnivariateRealFunction) atan0, (-1.0), (double) 8388607, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1295()  throws Throwable  {
    try {
      double double0 = (-1.0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      double double1 = 0.6918073919491974;
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double2 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-3958.4085483207164), 0.6918073919491974, allowedSolution0);
      double double3 = (-2013.21611441049);
      AllowedSolution allowedSolution1 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,517) exceeded: evaluations
      regulaFalsiSolver0.solve((-1517), (UnivariateRealFunction) atan0, (double) (-1517), (-1.8044266774742005E-18), (-2013.21611441049), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test956()  throws Throwable  {
    try {
      double double0 = (-1.0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      double double1 = 1.0E-6;
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double2 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-3958.4085483207164), 1.0E-6, allowedSolution0);
      double double3 = (-2013.21611441049);
      AllowedSolution allowedSolution1 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,517) exceeded: evaluations
      regulaFalsiSolver0.solve((-1517), (UnivariateRealFunction) atan0, (double) (-1517), 0.0, (-2013.21611441049), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test621()  throws Throwable  {
    try {
      double double0 = (-1.0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      PegasusSolver pegasusSolver0 = new PegasusSolver();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double1 = pegasusSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-1.0), 953.285973820353, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-933) exceeded: evaluations
      regulaFalsiSolver0.solve((-933), (UnivariateRealFunction) atan0, (-4327.2), (-4327.2), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test68()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1130.0));
      int int0 = 709;
      Sigmoid sigmoid0 = new Sigmoid();
      UnivariateRealFunction univariateRealFunction0 = sigmoid0.derivative();
      double double0 = 1132.1309;
      double double1 = 0.0;
      UnivariateRealFunction univariateRealFunction1 = sigmoid0.derivative();
      UnivariateRealFunction univariateRealFunction2 = sigmoid0.derivative();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double2 = regulaFalsiSolver0.solve_original(709, univariateRealFunction0, (-1012.6213114291379), 1132.1309, 0.0, allowedSolution0);
      int int1 = 3879;
      UnivariateRealFunction univariateRealFunction3 = sigmoid0.derivative();
      double double3 = 0.5;
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      double double4 = regulaFalsiSolver0.solve(3879, (UnivariateRealFunction) sigmoid0, (-2487.576505), (-300.297981), 0.5, allowedSolution1);
      int int2 = 2889;
      UnivariateRealFunction univariateRealFunction4 = sigmoid0.derivative();
      AllowedSolution allowedSolution2 = AllowedSolution.RIGHT_SIDE;
      double double5 = regulaFalsiSolver0.solve(2889, univariateRealFunction0, 2004.855909, 0.5, allowedSolution2);
      AllowedSolution allowedSolution3 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      regulaFalsiSolver0.solve(0, univariateRealFunction1, (-2170.0173661), (double) 0, allowedSolution3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62()  throws Throwable  {
    try {
      double double0 = (-1.0);
      PegasusSolver pegasusSolver0 = new PegasusSolver((-1.0));
      Ceil ceil0 = new Ceil();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double1 = pegasusSolver0.solve(4, (UnivariateRealFunction) ceil0, (-1416.91833045226), 234.0, allowedSolution0);
      Ulp ulp0 = new Ulp();
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [1,380.837, -2,002.55]
      pegasusSolver0.solve(4, (UnivariateRealFunction) ulp0, 1380.837247, (-2002.54995588), (-1.0), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(2.0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      int int0 = 20;
      Atan atan0 = new Atan();
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double0 = illinoisSolver0.solve_original(20, atan0, (-756.730975311856), 2.0, (-857.918472), allowedSolution0);
      Sinc sinc0 = new Sinc();
      boolean boolean0 = illinoisSolver0.isSequence(0.0, 0.0, 3355.381920447);
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0.167, 0.031]
      illinoisSolver0.solve(20, (UnivariateRealFunction) sinc0, 0.1666666505023083, 0.031, (double) 20, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      int int0 = 1185;
      double double0 = (-3115.28);
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double1 = regulaFalsiSolver0.solve_original(1185, power0, 182.0, 1680.8, 0.0, allowedSolution0);
      int int1 = (-1);
      Rint rint0 = new Rint();
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      double double2 = regulaFalsiSolver0.computeObjectiveValue(1437.1757104);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1) exceeded: evaluations
      regulaFalsiSolver0.solve((-1), (UnivariateRealFunction) rint0, 0.5, 182.0, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -1]
      regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, 1.0E-6, (-1.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4()  throws Throwable  {
    try {
      PegasusSolver pegasusSolver0 = new PegasusSolver(0.0);
      Gaussian gaussian0 = new Gaussian(0.0, 1.0E-6);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      pegasusSolver0.solve(0, (UnivariateRealFunction) gaussian0, (-1.0), 2.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13075()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      int int0 = regulaFalsiSolver0.getEvaluations();
      int int1 = 2137729965;
      double double0 = 1.0E-6;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      regulaFalsiSolver0.solve(2137729965, (UnivariateRealFunction) sin0, 1.0E-6, 622.0328923, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12498()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      int int0 = regulaFalsiSolver0.getEvaluations();
      int int1 = regulaFalsiSolver0.getEvaluations();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      regulaFalsiSolver0.solve(2137729965, (UnivariateRealFunction) sin0, 1.0E-6, 622.0328923, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9068()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      int int0 = regulaFalsiSolver0.getEvaluations();
      double double0 = 1.0E-6;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      regulaFalsiSolver0.solve(2137729965, (UnivariateRealFunction) sin0, 1.0E-6, 622.0328923, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11811()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      int int0 = regulaFalsiSolver0.getEvaluations();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      regulaFalsiSolver0.solve(2137729965, (UnivariateRealFunction) sin0, 1.0E-6, 622.0328923, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8177()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13489()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sinh sinh0 = new Sinh();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-1763.1941913036));
      int int0 = 81;
      RegulaFalsiSolver regulaFalsiSolver2 = new RegulaFalsiSolver((-521.4), 85.0, 1.0E-6);
      RegulaFalsiSolver regulaFalsiSolver3 = new RegulaFalsiSolver(1.0E-15, 1.0E-15);
      double double0 = (-958.75892116);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (81) exceeded: evaluations
      regulaFalsiSolver3.solve(81, (UnivariateRealFunction) sinh0, (-958.75892116), 0.5, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13676()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sinh sinh0 = new Sinh();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-1763.1941913036));
      RegulaFalsiSolver regulaFalsiSolver2 = new RegulaFalsiSolver((-521.4), 85.0, (-1763.1941913036));
      RegulaFalsiSolver regulaFalsiSolver3 = new RegulaFalsiSolver(1.0E-15, 1.0E-15);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (81) exceeded: evaluations
      regulaFalsiSolver3.solve(81, (UnivariateRealFunction) sinh0, (-958.75892116), 0.5, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7355()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Signum signum0 = new Signum();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(14, (UnivariateRealFunction) signum0, (-1.0), (double) 14, (-1.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5408()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sinh sinh0 = new Sinh();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-1764.2788534142421));
      double double0 = (-521.4);
      RegulaFalsiSolver regulaFalsiSolver2 = new RegulaFalsiSolver(1.0E-15, 81);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (81) exceeded: evaluations
      regulaFalsiSolver2.solve(81, (UnivariateRealFunction) sinh0, (-958.75892116), 1.0E-15, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3481()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double0 = regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (1) exceeded: evaluations
      regulaFalsiSolver0.solve(1, (UnivariateRealFunction) sin0, (double) 1, (-1086.7081234), 0.11764700710773468);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15082()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(349, (UnivariateRealFunction) sin0, 11.0, 1220.7122435, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16078()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(170, (UnivariateRealFunction) sin0, (double) 170, 941.3749705188474, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18480()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-1614.959), (-4157.855752795), 0.0);
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-2471.99700671));
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver1.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18472()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-1614.959), (-2471.99700671), 0.0);
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-2471.99700671));
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver1.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18474()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-2471.99700671), (-2471.99700671), 0.0);
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-2471.99700671));
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver1.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18441()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-1614.959), (-4156.801062929601), 0.0);
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-2471.99700671));
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver1.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13523()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-1614.959), (-2471.99700671), 0.46858190584798315);
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-2471.99700671));
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver1.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13513()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-1614.959), (-2471.99700671), 0.0);
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-2471.99700671));
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double0 = regulaFalsiSolver1.solve_original(193, sin0, (-2764.364889101515), (-630.3376163618259), (-225.0), allowedSolution0);
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver1.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13510()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-1614.959), (-2471.99700671), 0.0);
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-2471.99700671));
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver1.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12792()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-2471.99700671));
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver1.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12361()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(0.0, 0.0, (-1614.959));
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-4157.855752795));
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(193, (UnivariateRealFunction) sin0, (-4157.855752795), 1693.846322, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11545()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-1614.959), (-2471.99700671), (-2471.99700671));
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-2471.99700671));
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver1.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18438()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12911()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
      int int0 = 64;
      double double1 = (-20.62072717);
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [-20.621, 1,105.841], values: [-0.98, -0]
      regulaFalsiSolver0.solve(64, (UnivariateRealFunction) sin0, (-20.62072717), 1105.8406130636074, (-11.431044873469709), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9690()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      Sin sin1 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      AllowedSolution allowedSolution1 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(873, (UnivariateRealFunction) sin1, 1.570796251296997, (double) 873, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [1,074.117, 380.133]
      regulaFalsiSolver0.solve(873, (UnivariateRealFunction) sin1, 1074.1172475225867, 380.13271108436123, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8595()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-2471.99700671), (-2471.99700671), (-0.7484755649695959));
      Sin sin0 = new Sin();
      int int0 = regulaFalsiSolver0.getEvaluations();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(1561, (UnivariateRealFunction) sin0, (-0.06533811760197786), 0.8883721328058414, 0.8883721328058414, allowedSolution0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(193, (UnivariateRealFunction) sin0, (-2471.99700671), (-225.0), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4753()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(4569, (UnivariateRealFunction) sin0, 0.5, 349.64364, 0.5, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4351()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(0.0, 40.19140625, 40.19140625);
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(0.0);
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double0 = regulaFalsiSolver0.solve(3684, (UnivariateRealFunction) sin0, (-3.141592653589793), 321.9, 40.19140625, allowedSolution0);
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [3,684, -117.647]
      regulaFalsiSolver0.solve(1720, (UnivariateRealFunction) sin0, (double) 3684, (-117.646792745), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3921()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      Sin sin1 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(349, (UnivariateRealFunction) sin1, 11.0, 1220.7122435, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22092()  throws Throwable  {
    try {
      Power power0 = new Power((-828));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-828));
      double double0 = regulaFalsiSolver0.solve(219, (UnivariateRealFunction) sin0, 13.07, 1580.4122721399995, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      double double2 = regulaFalsiSolver0.doSolve();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      double double3 = illinoisSolver0.solve(4, (UnivariateRealFunction) power0, 1.0, 13.07, allowedSolution0);
      Logistic logistic0 = new Logistic((-1231), 0.3432179608534359, (-828), 13.07, 1.0E-6, 13.07);
      UnivariateRealFunction univariateRealFunction0 = logistic0.derivative();
      double double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 13.07, 1441.991027997715);
      double double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, (double) (-1231), 13.07, 1.23046875, allowedSolution0);
      double double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 13.07;
      doubleArray0[1] = 13.07;
      doubleArray0[2] = 1.23046875;
      doubleArray0[3] = (double) (-1231);
      doubleArray0[4] = 1.23046875;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction1 = polynomialFunction0.derivative();
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21451()  throws Throwable  {
    try {
      Power power0 = new Power((-828));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-828));
      double double0 = regulaFalsiSolver0.solve(219, (UnivariateRealFunction) sin0, 13.07, 1580.4122721399995, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      double double2 = regulaFalsiSolver0.doSolve();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      double double3 = illinoisSolver0.solve(4, (UnivariateRealFunction) power0, 1.0, 35.7335207, allowedSolution0);
      Logistic logistic0 = new Logistic((-1214), 0.3432179608534359, (-828), 35.7335207, (-0.9562847200018806), 35.7335207);
      UnivariateRealFunction univariateRealFunction0 = logistic0.derivative();
      double double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 35.7335207, 1441.991027997715);
      double double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, (double) (-1214), 35.7335207, 1.23046875, allowedSolution0);
      double double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 35.7335207;
      doubleArray0[1] = 35.7335207;
      doubleArray0[2] = 1.23046875;
      doubleArray0[3] = (double) (-1214);
      doubleArray0[4] = 1.23046875;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction1 = polynomialFunction0.derivative();
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20396()  throws Throwable  {
    try {
      Power power0 = new Power((-828));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-828));
      double double0 = regulaFalsiSolver0.solve(219, (UnivariateRealFunction) sin0, 13.07, 1580.4122721399995, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      double double2 = regulaFalsiSolver0.doSolve();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      double double3 = illinoisSolver0.solve(4, (UnivariateRealFunction) power0, 1.0, 35.7335207, allowedSolution0);
      Logistic logistic0 = new Logistic((-1214), 0.3432179608534359, (-828), 35.7335207, 1.0E-6, 35.7335207);
      UnivariateRealFunction univariateRealFunction0 = logistic0.derivative();
      double double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 35.7335207, 1441.991027997715);
      double double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, (double) (-1214), 35.7335207, 1.23046875, allowedSolution0);
      double double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 35.7335207;
      doubleArray0[1] = 35.7335207;
      doubleArray0[2] = 1.23046875;
      doubleArray0[3] = (double) (-1214);
      doubleArray0[4] = 1.23046875;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction1 = polynomialFunction0.derivative();
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19203()  throws Throwable  {
    try {
      Power power0 = new Power((-828));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-828));
      double double0 = regulaFalsiSolver0.solve(219, (UnivariateRealFunction) sin0, 13.07, 1580.4122721399995, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      double double2 = regulaFalsiSolver0.doSolve();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      double double3 = illinoisSolver0.solve(4, (UnivariateRealFunction) power0, 1.0, 35.7335207, allowedSolution0);
      Logistic logistic0 = new Logistic((-1231), 0.3432179608534359, (-828), 35.7335207, 1.0E-6, 35.7335207);
      UnivariateRealFunction univariateRealFunction0 = logistic0.derivative();
      double double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 35.7335207, 1441.991027997715);
      double double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, (double) (-1231), 35.7335207, 1.23046875, allowedSolution0);
      double double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 35.7335207;
      doubleArray0[1] = 35.7335207;
      doubleArray0[2] = 1.23046875;
      doubleArray0[3] = (double) (-1231);
      doubleArray0[4] = 1.23046875;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction1 = polynomialFunction0.derivative();
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23608()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23435()  throws Throwable  {
    try {
      Power power0 = new Power((-828));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-828));
      double double0 = regulaFalsiSolver0.solve(219, (UnivariateRealFunction) sin0, 13.07, 1580.4122721399995, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      double double2 = regulaFalsiSolver0.doSolve();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      double double3 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      Logistic logistic0 = new Logistic((-1231), 0.3432179608534359, (-828), 1.0E-6, 1.0E-6, 1.0E-6);
      UnivariateRealFunction univariateRealFunction0 = logistic0.derivative();
      double double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 1.0E-6, 1441.991027997715);
      double double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, (double) (-1231), 1.0, 1.0E-6, allowedSolution0);
      double double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = 1.0E-6;
      doubleArray0[1] = 1.0;
      doubleArray0[2] = 1441.991027997715;
      doubleArray0[3] = (double) (-1231);
      doubleArray0[4] = (double) 219;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction1 = polynomialFunction0.derivative();
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [0.5, 1,133.854], values: [629.241, 1,272,210,230,025.04]
      regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12049()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1.0E-6, 1.0E-6, 1.0E-6);
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-829));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      int int0 = regulaFalsiSolver0.getEvaluations();
      double double0 = regulaFalsiSolver0.solve(2126885791, (UnivariateRealFunction) sin0, 1.0E-6, 608.379899068, allowedSolution1);
      regulaFalsiSolver0.setup(712830753, sin0, 0.11764700710773468, (-2.3761690138388237E-14), 1580.4122721399995);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(229, (UnivariateRealFunction) sin0, 13.62361489883999, 1580.4122721399995, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10178()  throws Throwable  {
    try {
      int int0 = (-828);
      Power power0 = new Power((-828));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-828));
      int int1 = 219;
      double double0 = 13.07;
      double double1 = regulaFalsiSolver0.solve(219, (UnivariateRealFunction) sin0, 13.07, 1580.4122721399995, allowedSolution0);
      double double2 = regulaFalsiSolver0.doSolve();
      double double3 = regulaFalsiSolver0.doSolve();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(219);
      double double4 = illinoisSolver0.solve(219, (UnivariateRealFunction) power0, 13.07, 1.1441884573995478, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-352) exceeded: evaluations
      illinoisSolver0.solve((-352), (UnivariateRealFunction) sin0, 1.0E-6, (-732.0), 1881.6721);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9696()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double0 = regulaFalsiSolver0.solve(232, (UnivariateRealFunction) sin0, (-1235.243777), (double) 232, 13.05775081725642, allowedSolution0);
      Cbrt cbrt0 = new Cbrt();
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      double double1 = regulaFalsiSolver0.solve(5, (UnivariateRealFunction) sin0, (double) (-2112), 1.0E-6, allowedSolution1);
      Cosh cosh0 = new Cosh();
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [-1,948.634, -919.64], values: [\u221E, \u221E]
      regulaFalsiSolver0.solve(179, (UnivariateRealFunction) cosh0, (-1948.634), (-919.6396244), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9633()  throws Throwable  {
    try {
      Power power0 = new Power((-828));
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-828));
      int int0 = 1256;
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double0 = regulaFalsiSolver0.solve(1256, (UnivariateRealFunction) sin0, (-571.772), 0.015364624059747823, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      double double2 = regulaFalsiSolver0.doSolve();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      double double3 = regulaFalsiSolver0.doSolve();
      double double4 = 3316.3843250141;
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-828) exceeded: evaluations
      regulaFalsiSolver0.solve((-828), (UnivariateRealFunction) power0, 0.015364624059747823, 3316.3843250141, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7992()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      int int0 = 232;
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double0 = regulaFalsiSolver0.solve(232, (UnivariateRealFunction) sin0, (-1235.243777), (double) 232, 13.05775081725642, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-2,112) exceeded: evaluations
      regulaFalsiSolver0.solve((-2112), (UnivariateRealFunction) sin0, 1.0E-6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5494()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(652, (UnivariateRealFunction) sin0, (-1235.243777), (double) 652, 13.05775081725642, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5206()  throws Throwable  {
    try {
      Power power0 = new Power((-828));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-828));
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver(0.11547383268744818, 1915.0, (-2433.43816357));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(235, (UnivariateRealFunction) sin0, (double) (-828), (-3.2567233800787843E-25), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4953()  throws Throwable  {
    try {
      Power power0 = new Power((-828));
      Sin sin0 = new Sin();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-828), 1.0E-6, 1.0E-6);
      Power power1 = new Power((-1205.00448053));
      Sin sin1 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-829));
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(1716, (UnivariateRealFunction) sin1, (-2330.0), 1580.4122721399995, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [-842.958, 0], values: [\uFFFD, \u221E]
      regulaFalsiSolver0.solve(1716, (UnivariateRealFunction) power1, (-842.958), 1.0E-6, (-754.3739184597), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3241()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      int int0 = 232;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(232, (UnivariateRealFunction) sin0, (-1235.243777), (double) 232, 13.05775081725642, allowedSolution0);
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(232, 13.05775081725642);
      int int1 = 3;
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [-1,966.13, 2,388.032], values: [0.486, 0.409]
      illinoisSolver0.solve(3, (UnivariateRealFunction) sin0, (-1966.13), 2388.032, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1729()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1.0E-6, 1.0E-6, 1.0E-6);
      Power power0 = new Power((-829));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-829));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(219, (UnivariateRealFunction) sin0, 13.62361489883999, 1580.4122721399995, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18206()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17631()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-3048.90453913768));
      Atan atan0 = new Atan();
      IllinoisSolver illinoisSolver1 = new IllinoisSolver((-3048.90453913768));
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(0.3333333333332802, (-1065.5388232321984));
      Expm1 expm1_0 = new Expm1();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(1801, (UnivariateRealFunction) expm1_0, (-131.9688003216584), (double) 68, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18144()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-3048.90453913768));
      Atan atan0 = new Atan();
      double double0 = (-1065.5388232321984);
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-3048.90453913768), (-1065.5388232321984), 0.3333333333332802);
      Expm1 expm1_0 = new Expm1();
      double double1 = (-104.12121432618684);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (89) exceeded: evaluations
      regulaFalsiSolver0.solve(89, (UnivariateRealFunction) expm1_0, (-104.12121432618684), (double) 89, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18416()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-3048.90453913768));
      Atan atan0 = new Atan();
      IllinoisSolver illinoisSolver1 = new IllinoisSolver((-1065.5388232321984), (-3048.90453913768));
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(0.3333333333332802, (-1065.5388232321984));
      Expm1 expm1_0 = new Expm1();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      regulaFalsiSolver0.solve(1817, (UnivariateRealFunction) expm1_0, (-131.9688003216584), (double) 89, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}