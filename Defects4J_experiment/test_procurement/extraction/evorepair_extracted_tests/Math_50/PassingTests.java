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

public class PassingTests {

public void test864()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      Minus minus0 = new Minus();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      double double0 = illinoisSolver0.solve(69, (UnivariateRealFunction) minus0, (double) (-1), 0.25, (-4206.966633143545));
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.[7:Of!k7
      BaseSecantSolver.Method.valueOf("[7:Of!k7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4735()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = (-3115.28);
      int int0 = 5;
      Rint rint0 = new Rint();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double1 = regulaFalsiSolver0.solve(5, (UnivariateRealFunction) rint0, (-3115.28), (double) 5, allowedSolution0);
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double2 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution1);
      Rint rint1 = new Rint();
      int int1 = regulaFalsiSolver0.getMaxEvaluations();
      double double3 = regulaFalsiSolver0.doSolve();
      int int2 = 734;
      Exp exp0 = new Exp();
      double double4 = 0.27335082938230754;
      AllowedSolution allowedSolution2 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [3.299, 0.273]
      regulaFalsiSolver0.solve_original(734, exp0, 3.298782578350142, 0.27335082938230754, 376.0429167371777, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4437()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Rint rint0 = new Rint();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(5, (UnivariateRealFunction) rint0, (-3115.28), (double) 5, allowedSolution0);
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double1 = 3.298782578350142;
      double double2 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution1);
      Rint rint1 = new Rint();
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      double double3 = regulaFalsiSolver0.doSolve();
      int int1 = 734;
      Exp exp0 = new Exp();
      double double4 = 0.27335082938230754;
      AllowedSolution allowedSolution2 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [3.299, 0.273]
      regulaFalsiSolver0.solve_original(734, exp0, 3.298782578350142, 0.27335082938230754, 376.0429167371777, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4124()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Rint rint0 = new Rint();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(5, (UnivariateRealFunction) rint0, (-3115.28), (double) 5, allowedSolution0);
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double1 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution1);
      Rint rint1 = new Rint();
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      double double2 = regulaFalsiSolver0.doSolve();
      Exp exp0 = new Exp();
      double double3 = 0.27335082938230754;
      AllowedSolution allowedSolution2 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [3.299, 0.273]
      regulaFalsiSolver0.solve_original(734, exp0, 3.298782578350142, 0.27335082938230754, 376.04292, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4123()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Rint rint0 = new Rint();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(5, (UnivariateRealFunction) rint0, (-3115.28), (double) 5, allowedSolution0);
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double1 = 3.298782578350142;
      double double2 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution1);
      Rint rint1 = new Rint();
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      double double3 = regulaFalsiSolver0.doSolve();
      Exp exp0 = new Exp();
      double double4 = 0.27335082938230754;
      AllowedSolution allowedSolution2 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [3.299, 0.273]
      regulaFalsiSolver0.solve_original(734, exp0, 3.298782578350142, 0.27335082938230754, 376.0429167371777, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3968()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = (-3115.28);
      Rint rint0 = new Rint();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double1 = regulaFalsiSolver0.solve(5, (UnivariateRealFunction) rint0, (-3115.28), (double) 5, allowedSolution0);
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double2 = 3.298782578350142;
      double double3 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution1);
      Rint rint1 = new Rint();
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      double double4 = regulaFalsiSolver0.doSolve();
      Exp exp0 = new Exp();
      double double5 = 0.27335082938230754;
      AllowedSolution allowedSolution2 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [3.299, 0.273]
      regulaFalsiSolver0.solve_original(734, exp0, 3.298782578350142, 0.27335082938230754, 376.0429167371777, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3534()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Rint rint0 = new Rint();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(5, (UnivariateRealFunction) rint0, (-3115.28), (double) 5, allowedSolution0);
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double1 = 2836.6197232965;
      double double2 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution1);
      Rint rint1 = new Rint();
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      double double3 = regulaFalsiSolver0.doSolve();
      Exp exp0 = new Exp();
      double double4 = 0.27335082938230754;
      AllowedSolution allowedSolution2 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [3.299, 0.273]
      regulaFalsiSolver0.solve_original(734, exp0, 3.298782578350142, 0.27335082938230754, 376.0429167371777, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4370()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = (-3115.28);
      int int0 = 5;
      Rint rint0 = new Rint();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double1 = regulaFalsiSolver0.solve(5, (UnivariateRealFunction) rint0, (-3115.28), (double) 5, allowedSolution0);
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double2 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution1);
      Rint rint1 = new Rint();
      int int1 = regulaFalsiSolver0.getMaxEvaluations();
      double double3 = regulaFalsiSolver0.doSolve();
      Exp exp0 = new Exp();
      double double4 = 0.27335082938230754;
      AllowedSolution allowedSolution2 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [3.299, 0.273]
      regulaFalsiSolver0.solve_original(734, exp0, 3.298782578350142, 0.27335082938230754, 376.0429167371777, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4732()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      double double0 = 1.0E-6;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double1 = (-3958.4085483207164);
      double double2 = regulaFalsiSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-3958.4085483207164), 1.0E-6, allowedSolution0);
      double double3 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      Ulp ulp0 = new Ulp();
      Logit logit0 = new Logit((-3958.4085483207164), 8388607);
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      int int0 = 404350951;
      double double4 = regulaFalsiSolver0.solve(404350951, (UnivariateRealFunction) atan0, (-171.4), (double) 404350951, allowedSolution1);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.=?Mr:1zH!
      BaseSecantSolver.Method.valueOf("=?Mr:1zH!");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4666()  throws Throwable  {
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
      double double3 = regulaFalsiSolver0.solve(404350951, (UnivariateRealFunction) atan0, (-171.4), (double) 404350951, allowedSolution1);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.=?Mr:1zH!
      BaseSecantSolver.Method.valueOf("=?Mr:1zH!");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4127()  throws Throwable  {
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
      double double3 = regulaFalsiSolver0.solve(404350948, (UnivariateRealFunction) atan0, (-171.4), (double) 404350948, allowedSolution1);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.=?Mr:1zH!
      BaseSecantSolver.Method.valueOf("=?Mr:1zH!");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4780()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      int int0 = 1185;
      int int1 = 5;
      Rint rint0 = new Rint();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(5, (UnivariateRealFunction) rint0, (-3115.28), (double) 5, allowedSolution0);
      Power power0 = new Power((-3115.28));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double1 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution1);
      Rint rint1 = new Rint();
      int int2 = regulaFalsiSolver0.getMaxEvaluations();
      double double2 = regulaFalsiSolver0.doSolve();
      Exp exp0 = new Exp();
      double double3 = 0.27335082938230754;
      AllowedSolution allowedSolution2 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [3.299, 0.273]
      regulaFalsiSolver0.solve_original(734, exp0, 3.298782578350142, 0.27335082938230754, 376.0429167371777, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test606()  throws Throwable  {
    try {
      double double0 = 0.0;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(0.0);
      int int0 = 1291;
      Sigmoid sigmoid0 = new Sigmoid();
      UnivariateRealFunction univariateRealFunction0 = sigmoid0.derivative();
      UnivariateRealFunction univariateRealFunction1 = sigmoid0.derivative();
      UnivariateRealFunction univariateRealFunction2 = sigmoid0.derivative();
      UnivariateRealFunction univariateRealFunction3 = sigmoid0.derivative();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1134.0, (-2475.28066193513), 1291);
      double double1 = illinoisSolver0.solve(1527300534, univariateRealFunction2, 0.0, (double) 1527300534, allowedSolution0);
      String string0 = "$VALUES";
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.$VALUES
      BaseSecantSolver.Method.valueOf("$VALUES");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3581()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Atan atan0 = new Atan();
      PegasusSolver pegasusSolver0 = new PegasusSolver();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double0 = pegasusSolver0.solve(8388607, (UnivariateRealFunction) atan0, (-1.0), 953.285973820353, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [2.467, -1]
      pegasusSolver0.solve_original(8388607, atan0, 2.466607513677716, (-1.0), 953.285973820353, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7988()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(0.0, 40.19140625, 40.19140625);
      Sin sin0 = new Sin();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(0.0);
      int int0 = regulaFalsiSolver0.getEvaluations();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double0 = regulaFalsiSolver0.solve(193, (UnivariateRealFunction) sin0, (-874.39484591425), 40.19140625, allowedSolution0);
      String string0 = "";
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.
      BaseSecantSolver.Method.valueOf("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test471()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.$VALUES
      BaseSecantSolver.Method.valueOf("$VALUES");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1964()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(232, (UnivariateRealFunction) sin0, (-1235.243777), (double) 232, 13.05775081725642, allowedSolution0);
      double double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [-1,235.244, 13.058], values: [0.563, 0.472]
      regulaFalsiSolver0.solve_original(232, sin0, (-1235.243777), 13.05775081725642, (-1235.243777), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13504()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver(1.01, 1.01, 1.01);
      Minus minus0 = new Minus();
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      Sinh sinh0 = new Sinh();
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      double double1 = regulaFalsiSolver1.solve(10, (UnivariateRealFunction) sinh0, (-214.1948), (double) 427, allowedSolution1);
      AllowedSolution allowedSolution2 = AllowedSolution.ANY_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [5, -1,708.345]
      regulaFalsiSolver0.solve_original(10, sinh0, 5, (-1708.3446), 5, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12772()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double0 = regulaFalsiSolver0.solve(2056, (UnivariateRealFunction) sin0, (-2.592021113628458), (double) 2056, (-2.592021113628458), allowedSolution0);
      Ulp ulp0 = new Ulp();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver(529.1, 529.1, 2056);
      regulaFalsiSolver1.setup(2056, sin0, (-1403.54859384), 1.125, 2056);
      Tanh tanh0 = new Tanh();
      double double1 = regulaFalsiSolver1.solve(3, (UnivariateRealFunction) tanh0, (-2.592021113628458), (double) 2056, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (3) exceeded: evaluations
      regulaFalsiSolver1.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6845()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      int int0 = regulaFalsiSolver0.getEvaluations();
      boolean boolean0 = regulaFalsiSolver0.isSequence(2.3841857910019882E-8, 2.3841857910019882E-8, (-1.0));
      double double0 = regulaFalsiSolver0.solve(1416, (UnivariateRealFunction) sin0, (double) 0, (double) 0, allowedSolution0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      Log log0 = new Log();
      AllowedSolution allowedSolution1 = AllowedSolution.LEFT_SIDE;
      double double1 = regulaFalsiSolver0.solve(1416, (UnivariateRealFunction) log0, 0.0014062264545998172, (double) 1416, 0.0, allowedSolution1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.s
      BaseSecantSolver.Method.valueOf("s");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22447()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double0 = regulaFalsiSolver0.solve(261, (UnivariateRealFunction) sin0, 0.003, (double) 261, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      double double2 = 545.7991356;
      double double3 = regulaFalsiSolver0.solve(261, (UnivariateRealFunction) sin0, (-1.0), 0.003, 3.141592653589793);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (261) exceeded: evaluations
      regulaFalsiSolver0.solve_original(261, sin0, 0.12251582968756033, 545.7991356, 5.841429503355349, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23009()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      int int0 = 261;
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double0 = regulaFalsiSolver0.solve(261, (UnivariateRealFunction) sin0, 0.003, (double) 261, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (261) exceeded: evaluations
      regulaFalsiSolver0.solve_original(261, sin0, 0.12251582968756033, 545.7991356, 0.003, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20911()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      Sin sin0 = new Sin();
      int int0 = 261;
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double0 = regulaFalsiSolver0.solve(261, (UnivariateRealFunction) sin0, 0.003, (double) 261, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (261) exceeded: evaluations
      regulaFalsiSolver0.solve_original(261, sin0, 0.12251582968756033, 545.7991356, 5.841429503355349, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3094()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [437.13, 1,418.59], values: [-0.434, -0.987]
      regulaFalsiSolver0.solve_original(1751, sin0, 437.13, 1418.589716287514, (-2256.959), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17796()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(0.0);
      double double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      double double2 = regulaFalsiSolver0.doSolve();
      Gaussian gaussian0 = new Gaussian(0.041666666666621166, 1105.8406140636073);
      AllowedSolution allowedSolution1 = AllowedSolution.ANY_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1) exceeded: evaluations
      illinoisSolver0.solve_original((-1), gaussian0, 0.2990168397962653, (-1411.4395), 0.0880861464, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3920()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Rint rint0 = new Rint();
      double double0 = regulaFalsiSolver0.solve(3199, (UnivariateRealFunction) rint0, (double) 3199, 1.0E-6);
      // Undeclared exception: org.apache.commons.math.exception.NullArgumentException
      // null is not allowed
      regulaFalsiSolver0.setup(2405, (UnivariateRealFunction) null, 7.05792703916292E-14, (-3170.352), 155.77412728272);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5616()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1.0));
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(1114.5975170337613, 3915, 3915);
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(3915, (UnivariateRealFunction) harmonicOscillator0, 2.459335770279047E-7, (double) 3915, allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.element {0} is negative: {1}
      BaseSecantSolver.Method.valueOf("element {0} is negative: {1}");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16763()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(1.4456468917292502E-16);
      Tan tan0 = new Tan();
      double double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double1 = regulaFalsiSolver0.solve(1131, (UnivariateRealFunction) tan0, (-3340.5612210126214), 1.0E-6, allowedSolution0);
      PegasusSolver pegasusSolver0 = new PegasusSolver((-0.5), 1.4456468917292502E-16, (-0.16517077182996456));
      double double2 = pegasusSolver0.solve_original(1131, tan0, (-0.5), 1.5188589857594449E-18, 1.5188589857594449E-18, allowedSolution0);
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver(2229.0, (-679.1099242337));
      Cos cos0 = new Cos();
      double double3 = regulaFalsiSolver0.solve(1131, (UnivariateRealFunction) cos0, 46.958813834181, 527.2137689789657, allowedSolution0);
      double double4 = pegasusSolver0.doSolve();
      AllowedSolution allowedSolution1 = AllowedSolution.ANY_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (2) exceeded: evaluations
      regulaFalsiSolver1.solve_original(2, cos0, (-3340.5612210126214), (-0.16517077182996456), 306.3052837250067, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2473()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(288, (UnivariateRealFunction) sin0, (-1.0), 1836.0, allowedSolution0);
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      double double1 = regulaFalsiSolver0.solve(13335247, (UnivariateRealFunction) sin0, 0.0, (double) 13335247, allowedSolution1);
      PegasusSolver pegasusSolver0 = new PegasusSolver(0.0, 13335247, 1105.8406130636074);
      AllowedSolution allowedSolution2 = AllowedSolution.ANY_SIDE;
      double double2 = pegasusSolver0.solve_original(13335247, sin0, 0.011572398407906803, 1105.8406130636074, 0.0, allowedSolution2);
      PegasusSolver pegasusSolver1 = new PegasusSolver(13335247);
      // Declared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      pegasusSolver1.computeObjectiveValue(1105.7450617418974);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10689()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Sin sin0 = new Sin();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-1.0), (-1.0), 973.103);
      int int0 = 138;
      double double0 = regulaFalsiSolver1.solve(138, (UnivariateRealFunction) sin0, 0.15266333315164185, 2041.0, allowedSolution0);
      AllowedSolution allowedSolution1 = AllowedSolution.ANY_SIDE;
      double double1 = regulaFalsiSolver0.solve(138, (UnivariateRealFunction) sin0, 973.103, 981.8558539999159, (-1.0), allowedSolution1);
      AllowedSolution allowedSolution2 = AllowedSolution.ANY_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [138, -1]
      regulaFalsiSolver1.solve_original(138, sin0, 138, (-1.0), 707.217175108, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11363()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-6.632541523548316));
      Signum signum0 = new Signum();
      double double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double1 = regulaFalsiSolver0.solve(2148, (UnivariateRealFunction) signum0, (-8.489433698245461), 490.798, (double) 2148, allowedSolution0);
      double double2 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (2,148) exceeded: evaluations
      regulaFalsiSolver0.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6429()  throws Throwable  {
    try {
      double double0 = (-31.13251033464838);
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-31.13251033464838));
      Tanh tanh0 = new Tanh();
      double double1 = illinoisSolver0.solve(62, (UnivariateRealFunction) tanh0, 0.0, (double) 62, (-31.13251033464838));
      Gaussian gaussian0 = new Gaussian();
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double2 = illinoisSolver0.solve(555, (UnivariateRealFunction) tanh0, (double) (-3977), (double) 62, allowedSolution0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      AllowedSolution allowedSolution1 = AllowedSolution.BELOW_SIDE;
      int int0 = (-422);
      double double3 = 5.302208197316991E-15;
      AllowedSolution allowedSolution2 = AllowedSolution.BELOW_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0.606, 0.606]
      illinoisSolver0.solve_original(555, gaussian0, 0.6063438697270527, 0.6063438697270527, 1.0, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20_dup1()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-913.4972), (-913.4972), (-913.4972));
      int int0 = 2383;
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(2383, 0.0, 0.875);
      UnivariateRealFunction univariateRealFunction0 = harmonicOscillator0.derivative();
      double double0 = illinoisSolver0.solve(1059, univariateRealFunction0, (-877.488415), (-755.2973226), 0.0);
      Gaussian gaussian0 = null;
      gaussian0 = new Gaussian(1.0E-6, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-7.44321345601866E-11), (-7.44321345601866E-11), (-1.0));
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      Power power0 = new Power((-1993));
      double double0 = regulaFalsiSolver0.solve(2, (UnivariateRealFunction) power0, (-7.44321345601866E-11), (double) 2, 644.845345901);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,993) exceeded: evaluations
      regulaFalsiSolver0.solve_original((-1993), power0, (-1.0), (-1993), 0.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4099()  throws Throwable  {
    try {
      Tanh tanh0 = new Tanh();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(3.0149601153530493E11);
      int int0 = 1596;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(1596, (UnivariateRealFunction) tanh0, (-182.36585527259936), (double) 1596, (double) 1596, allowedSolution0);
      double double1 = regulaFalsiSolver0.doSolve();
      Logistic logistic0 = new Logistic((-704.2524542801272), 1596, 706.8170723637003, (-301.0), 706.8170723637003, 706.8170723637003);
      UnivariateRealFunction univariateRealFunction0 = logistic0.derivative();
      double double2 = regulaFalsiSolver0.solve(730, univariateRealFunction0, (-704.2524542801272), (-750.58), 3.0149601153530493E11);
      Atanh atanh0 = new Atanh();
      AllowedSolution allowedSolution1 = AllowedSolution.ANY_SIDE;
      double double3 = regulaFalsiSolver0.solve_original(2046529450, tanh0, (-704.2524542801272), 730, 1.0E-6, allowedSolution1);
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.
      BaseSecantSolver.Method.valueOf("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7641()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6442()  throws Throwable  {
    try {
      Tanh tanh0 = new Tanh();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(1394.43637, (-2421.87678473));
      Exp exp0 = new Exp();
      Sinh sinh0 = new Sinh();
      double double0 = regulaFalsiSolver0.solve(2, (UnivariateRealFunction) exp0, (-3821.34), 0.0);
      double double1 = 13.893483243923075;
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-2421.87678473));
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double2 = illinoisSolver0.solve(4, (UnivariateRealFunction) exp0, (-1.0), (-3821.34), allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (2) exceeded: evaluations
      regulaFalsiSolver0.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2330()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(2003294165, (-2891.093), 0.5);
      UnivariateRealFunction univariateRealFunction0 = harmonicOscillator0.derivative();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double0 = regulaFalsiSolver0.solve(2003294165, univariateRealFunction0, (-2891.093), 646.96, allowedSolution0);
      int int0 = 612406985;
      Minus minus0 = new Minus();
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double1 = regulaFalsiSolver0.solve_original(612406985, minus0, (-1.5707963267948966), 1006.8900845, (-0.9970987507462297), allowedSolution1);
      double double2 = regulaFalsiSolver0.doSolve();
      double double3 = regulaFalsiSolver0.doSolve();
      double double4 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.,x9I[|fP)Vg[reEIT.W
      BaseSecantSolver.Method.valueOf(",x9I[|fP)Vg[reEIT.W");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7280()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(2003294165, (UnivariateRealFunction) cos0, (-1050.9035563287898), (double) 2003294165, (-5.321930148390082E-5));
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.t
      BaseSecantSolver.Method.valueOf("t");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1000()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      PegasusSolver pegasusSolver0 = new PegasusSolver(0.5, 0.5, 0.5);
      int int0 = 4367;
      Cos cos0 = new Cos();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      int int1 = 5;
      double double0 = pegasusSolver0.solve(5, (UnivariateRealFunction) cos0, (-3684.26), (-1.0), allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (5) exceeded: evaluations
      pegasusSolver0.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test290()  throws Throwable  {
    try {
      double double0 = 2.479773539153719E-5;
      double double1 = (-3463.9);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(2.479773539153719E-5, (-3463.9), (-3463.9));
      Asin asin0 = new Asin();
      double double2 = (-2098.878);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double3 = regulaFalsiSolver0.solve(21, (UnivariateRealFunction) asin0, (-2098.878), 0.0, allowedSolution0);
      BaseSecantSolver.Method baseSecantSolver_Method0 = BaseSecantSolver.Method.valueOf("REGULA_FALSI");
      int int0 = 2287;
      Logit logit0 = new Logit();
      double double4 = regulaFalsiSolver0.solve(2287, (UnivariateRealFunction) asin0, 0.0, 5.0103794955935567E-8, 6.123233995736766E-17, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [305.748, -659]
      regulaFalsiSolver0.verifyBracketing(305.7478807500644, (-659.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3053()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver(3408.8767398, 3408.8767398, 3408.8767398);
      int int0 = 986;
      double double0 = regulaFalsiSolver1.solve(986, (UnivariateRealFunction) cos0, (-1952.08405), (double) 986, 2071.03106);
      Log1p log1p0 = new Log1p();
      double double1 = 15.0;
      PegasusSolver pegasusSolver0 = new PegasusSolver(15.0);
      RegulaFalsiSolver regulaFalsiSolver2 = new RegulaFalsiSolver((-1039.1699112579852));
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      regulaFalsiSolver2.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2245()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      double double1 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: java.lang.NullPointerException
      // Name is null
      BaseSecantSolver.Method.valueOf((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup1()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test853()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6479()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, (-1639.8751128626866), 685.967824);
      Exp exp0 = new Exp();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double1 = pegasusSolver0.solve_original(5, cos0, 1325.540789136, 2071.2854773, (-1639.8751128626866), allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.
      BaseSecantSolver.Method.valueOf("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6417()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      double double1 = 685.967824;
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, (-1639.8751128626866), 685.967824);
      int int0 = 5;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double2 = pegasusSolver0.solve_original(5, cos0, 1325.540789136, 2071.2854773, (-1639.8751128626866), allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.
      BaseSecantSolver.Method.valueOf("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6364()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      double double1 = (-1639.8751128626866);
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, (-1639.8751128626866), 685.967824);
      int int0 = 5;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double2 = pegasusSolver0.solve_original(5, cos0, 1325.540789136, 2071.2854773, (-1639.8751128626866), allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.
      BaseSecantSolver.Method.valueOf("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6041()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, (-1639.8751128626866), 685.967824);
      Exp exp0 = new Exp();
      regulaFalsiSolver0.setup(4, exp0, (-1.0), (-4587.1031), 4);
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double1 = pegasusSolver0.solve_original(5, cos0, 1325.540789136, 2071.2854773, (-1639.8751128626866), allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.
      BaseSecantSolver.Method.valueOf("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5952()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, (-1639.8751128626866), 685.967824);
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double1 = pegasusSolver0.solve_original(5, cos0, 1325.540789136, 2071.2854773, (-1639.8751128626866), allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.
      BaseSecantSolver.Method.valueOf("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5651()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, (-1639.8751128626866), 685.967824);
      int int0 = 5;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double1 = pegasusSolver0.solve_original(5, cos0, 1325.540789136, 2071.2854773, (-1639.8751128626866), allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.
      BaseSecantSolver.Method.valueOf("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5628()  throws Throwable  {
    try {
      Cos cos0 = new Cos();
      int int0 = 19;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-2002.655992394909), 19, 19);
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = (-543.2);
      double double1 = regulaFalsiSolver0.solve(1042636698, (UnivariateRealFunction) cos0, (-543.2), 0.036, 0.41516044179785555, allowedSolution0);
      PegasusSolver pegasusSolver0 = new PegasusSolver((-2317.20376), (-1825.7115702992503));
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [-1,911.228, 0], values: [0.418, 1]
      pegasusSolver0.solve_original(39201037, cos0, (-1911.22792), 0.0, 1.0, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3747()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, 4.9E-324, 428.8273972150068);
      double double1 = pegasusSolver0.solve_original(5, cos0, (-4061.6832531), 5, 5, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (5) exceeded: evaluations
      pegasusSolver0.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3709()  throws Throwable  {
    try {
      Cos cos0 = new Cos();
      int int0 = 19;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-2002.655992394909), 19, 19);
      int int1 = 1584190073;
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(2350, (UnivariateRealFunction) cos0, (-2002.655992394909), (double) 1584190073, (-1825.7115702992503), allowedSolution0);
      PegasusSolver pegasusSolver0 = new PegasusSolver((-4.332300713841687E-14), 1.781818583911078E8);
      int int2 = (-2147466739);
      Sinh sinh0 = new Sinh();
      AllowedSolution allowedSolution1 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-2,147,466,739) exceeded: evaluations
      pegasusSolver0.solve_original((-2147466739), sinh0, (-519.426), 127042.85820499016, 63559.24619347695, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2845()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, 4.9E-324, 428.8273972150068);
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      double double1 = pegasusSolver0.solve_original(5, cos0, (-4061.6832531), 1325.540789136, 1325.540789136, allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.Ahhv$I0on@foO*\". $l
      BaseSecantSolver.Method.valueOf("Ahhv$I0on@foO*\". $l");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2682()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, 4.9E-324, 428.8273972150068);
      double double1 = pegasusSolver0.solve_original(5, cos0, (-4061.6832531), 1325.540789136, 1325.540789136, allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.Ahhv$I0on@foO*\". $l
      BaseSecantSolver.Method.valueOf("Ahhv$I0on@foO*\". $l");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2127()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      PegasusSolver pegasusSolver0 = new PegasusSolver(428.8273972150068, 4.9E-324, 428.8273972150068);
      double double1 = pegasusSolver0.solve_original(5, cos0, (-4061.6832531), 1325.540789136, 1325.540789136, allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.CONVERGENCE_FAILED
      BaseSecantSolver.Method.valueOf("CONVERGENCE_FAILED");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test145()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      boolean boolean0 = regulaFalsiSolver0.isSequence(19, 485.478282440628, 485.478282440628);
      double double0 = regulaFalsiSolver0.solve(19, (UnivariateRealFunction) cos0, (-2002.655992394909), (double) 19, 0.0);
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      regulaFalsiSolver0.solve_original(0, cos0, (-1823.694535408875), (-1823.694535408875), 0.0, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup2()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1242()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      PegasusSolver pegasusSolver0 = new PegasusSolver(833.9474098332084, 0.2857142686843872);
      int int0 = 872;
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double1 = pegasusSolver0.solve(872, (UnivariateRealFunction) gaussian0, 0.523599, (-492.0), allowedSolution0);
      double double2 = 57.2957763671875;
      Floor floor0 = new Floor();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -492]
      illinoisSolver0.verifySequence((-1373.45), 1.0000078987104644E-6, (-492.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test122()  throws Throwable  {
    try {
      PegasusSolver pegasusSolver0 = new PegasusSolver(819.3930335104718, (-3642.761), 819.3930335104718);
      int int0 = 379;
      Floor floor0 = new Floor();
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double0 = pegasusSolver0.solve(379, (UnivariateRealFunction) floor0, 1.0E-6, (-1377.0073), allowedSolution0);
      double double1 = 1542.0;
      double double2 = pegasusSolver0.solve(379, (UnivariateRealFunction) floor0, (-59.4137843716), 2254.52458, 1542.0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.`mr
      BaseSecantSolver.Method.valueOf("`mr");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup3()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2455()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      PegasusSolver pegasusSolver0 = new PegasusSolver(1.0, 2, (-2028.6215220488));
      Log1p log1p0 = new Log1p();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(2972.29, 0.15774510928738947, 1.0);
      Sinc sinc0 = new Sinc();
      double double1 = illinoisSolver0.solve(125, (UnivariateRealFunction) sinc0, (-275.2), 2054.73915397, 1.0);
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      regulaFalsiSolver1.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1116()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-0.2499999997677497), (-0.2499999997677497), 2.9469535256251344E-11);
      double double0 = illinoisSolver0.solve(34, (UnivariateRealFunction) cos0, 2.9469535256251344E-11, (double) 34, 1179.0);
      PegasusSolver pegasusSolver0 = new PegasusSolver((-1147.9023111853785), 2946.95352562, 2.9469535256251344E-11);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      pegasusSolver0.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test705()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Sigmoid sigmoid0 = new Sigmoid();
      UnivariateRealFunction univariateRealFunction0 = sigmoid0.derivative();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [428.827, 0]
      regulaFalsiSolver0.solve_original(629999422, univariateRealFunction0, 428.8273972150068, 1.0005061881201982E-6, 428.8273972150068, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37()  throws Throwable  {
    try {
      double double0 = 0.0;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(0.0, 0.0);
      int int0 = 633;
      Gaussian gaussian0 = new Gaussian();
      UnivariateRealFunction univariateRealFunction0 = gaussian0.derivative();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double1 = regulaFalsiSolver0.solve(633, (UnivariateRealFunction) gaussian0, 0.0, (double) 633, allowedSolution0);
      AllowedSolution allowedSolution1 = AllowedSolution.ANY_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      regulaFalsiSolver0.solve_original(0, univariateRealFunction0, 0.0, 0.0, (-2465.62), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(0.3333333333332802, 0.0, 0.0952233225107193);
      Logistic logistic0 = new Logistic(1024, 0.0952233225107193, (-750.45502576), (-1449.0), 3905.1584450094, 1024);
      UnivariateRealFunction univariateRealFunction0 = logistic0.derivative();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = illinoisSolver0.solve(1024, univariateRealFunction0, (-588.76144308048), (-391.983742544), allowedSolution0);
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,174) exceeded: evaluations
      illinoisSolver0.solve_original((-1174), logistic0, 1540.978499846, 915.39, (-750.45502576), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test513()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(1387, (UnivariateRealFunction) cos0, (double) 1387, 2216.5836306, (double) 1387);
      Logit logit0 = new Logit((-261.17015), (-933.2539));
      UnivariateRealFunction univariateRealFunction0 = logit0.derivative();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-933.2539), 976.9751, 866.2054416182887);
      double double1 = 1.0;
      double double2 = regulaFalsiSolver0.doSolve();
      IllinoisSolver illinoisSolver1 = new IllinoisSolver(1.0);
      int int0 = 61;
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [61, 0.5]
      illinoisSolver1.solve_original(61, univariateRealFunction0, 61, 0.5, 61, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup2()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1083()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Log log0 = new Log();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      int int0 = 756;
      double double0 = regulaFalsiSolver0.solve(756, (UnivariateRealFunction) log0, 4.9E-324, 1.000000000000002, 1.000000000000002, allowedSolution0);
      Logit logit0 = new Logit();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.start position ({0})
      BaseSecantSolver.Method.valueOf("start position ({0})");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test78()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1352.7), 633.2016733);
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (double) (-1782);
      doubleArray0[1] = (double) (-1782);
      doubleArray0[2] = (double) 786;
      PolynomialFunction polynomialFunction0 = new PolynomialFunction(doubleArray0);
      UnivariateRealFunction univariateRealFunction0 = polynomialFunction0.derivative();
      regulaFalsiSolver0.setup((-1782), univariateRealFunction0, 0.0875862700108075, (-1782), 0.375);
      Sinh sinh0 = new Sinh();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(786, (UnivariateRealFunction) sinh0, 0.0, (double) 786, allowedSolution0);
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double1 = regulaFalsiSolver0.solve_original(786, sinh0, 0.0, (-386.4312), (-1352.7), allowedSolution1);
      AllowedSolution allowedSolution2 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (-837) exceeded: evaluations
      regulaFalsiSolver0.solve_original((-837), sinh0, 0.0, 786, 633.2016733, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30_dup1()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      Cos cos0 = new Cos();
      double double0 = regulaFalsiSolver0.solve(606, (UnivariateRealFunction) cos0, (-1.0), 888.145, (-0.9832151798743755));
      Atanh atanh0 = new Atanh();
      Gaussian gaussian0 = new Gaussian();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.4z
      BaseSecantSolver.Method.valueOf("4z");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12648()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      Cos cos0 = new Cos();
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      int int0 = 1762;
      double double0 = illinoisSolver0.solve_original(1762, cos0, 0.19999954120254515, 939.1854459376394, 0.19999954120254515, allowedSolution0);
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      AllowedSolution allowedSolution1 = AllowedSolution.ANY_SIDE;
      double double1 = regulaFalsiSolver0.solve(1762, (UnivariateRealFunction) cos0, (-1527.8254113141), 939.1854459376394, 83.2522053201296, allowedSolution1);
      AllowedSolution allowedSolution2 = AllowedSolution.ANY_SIDE;
      Logit logit0 = new Logit();
      UnivariateRealFunction univariateRealFunction0 = logit0.derivative();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (1,762) exceeded: evaluations
      regulaFalsiSolver0.solve_original(1762, univariateRealFunction0, 0.0, 1762, 0.5, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10684()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      Atan atan0 = new Atan();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(760, (-1.0), 760);
      int int0 = illinoisSolver0.getMaxEvaluations();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      double double0 = regulaFalsiSolver0.solve(93, (UnivariateRealFunction) atan0, (-2103.9), (double) 93, allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      illinoisSolver0.solve_original(0, atan0, 0.5, 93, 7905452.130546271, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10311()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      Cos cos0 = new Cos();
      AllowedSolution allowedSolution0 = AllowedSolution.BELOW_SIDE;
      double double0 = illinoisSolver0.solve_original(1762, cos0, 0.19999954120254515, 939.1854459376394, 0.19999954120254515, allowedSolution0);
      double double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      AllowedSolution allowedSolution1 = AllowedSolution.ANY_SIDE;
      double double2 = regulaFalsiSolver0.solve(1762, (UnivariateRealFunction) cos0, (-1527.8254113141), 939.1854459376394, 1.0E-6, allowedSolution1);
      AllowedSolution allowedSolution2 = AllowedSolution.ANY_SIDE;
      Logit logit0 = new Logit();
      UnivariateRealFunction univariateRealFunction0 = logit0.derivative();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (1,762) exceeded: evaluations
      regulaFalsiSolver0.solve_original(1762, univariateRealFunction0, 0.0, 1762, 0.5, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1079()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-1671.0));
      Floor floor0 = new Floor();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double0 = regulaFalsiSolver0.solve(8505, (UnivariateRealFunction) floor0, 4112.8, 1.0E-15, allowedSolution0);
      int int0 = regulaFalsiSolver0.getMaxEvaluations();
      double double1 = regulaFalsiSolver0.computeObjectiveValue(1.9699272335463627E-8);
      regulaFalsiSolver0.setup(3, floor0, (-0.2149604590848489), 4112.8, (-3967.693615557343));
      double double2 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (3) exceeded: evaluations
      regulaFalsiSolver0.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test166()  throws Throwable  {
    try {
      double double0 = 0.0;
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(0.0, 111.71571717588);
      int int0 = 5;
      Sinh sinh0 = new Sinh();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY;
      double double2 = (-1516.8672204513591);
      double double3 = illinoisSolver0.solve(5, (UnivariateRealFunction) sinh0, 0.0, 0.0, (-1516.8672204513591));
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -1]
      illinoisSolver0.verifyInterval(4.979054679345897E-16, (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7843()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver();
      Sinc sinc0 = new Sinc();
      AllowedSolution allowedSolution0 = AllowedSolution.RIGHT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = regulaFalsiSolver0.solve_original(234, sinc0, (-0.14456423950401773), 1275.43616025129, 234, allowedSolution0);
      boolean boolean0 = regulaFalsiSolver0.isBracketing(234, (-3376.067514));
      double double1 = regulaFalsiSolver0.solve(234, (UnivariateRealFunction) sinc0, (-0.14456423950401773), 1482.7917694035932, 3123.4613);
      AllowedSolution allowedSolution1 = AllowedSolution.ABOVE_SIDE;
      double double2 = regulaFalsiSolver0.solve(234, (UnivariateRealFunction) sinc0, (-2178.729), 1.0E-6, (-0.14456423950401773), allowedSolution1);
      AllowedSolution allowedSolution2 = AllowedSolution.LEFT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [0, -0.145]
      regulaFalsiSolver0.solve_original(671, sinc0, 0.0, (-0.14456423950401773), 2.4923783594465688E-12, allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2224()  throws Throwable  {
    try {
      double double0 = (-3592.466613485425);
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(3.141592653589793, (-261.4988196910046), (-3592.466613485425));
      Sinc sinc0 = new Sinc();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-261.4988196910046));
      int int0 = 271238022;
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double1 = regulaFalsiSolver0.solve(12, (UnivariateRealFunction) sinc0, (-1601.412436007971), (-1.227385779425241E-22), (-261.4988196910046), allowedSolution0);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (12) exceeded: evaluations
      regulaFalsiSolver0.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60()  throws Throwable  {
    try {
      PegasusSolver pegasusSolver0 = new PegasusSolver(5233.938, 5233.938, 0.0);
      Constant constant0 = new Constant(0.0);
      double double0 = pegasusSolver0.solve(964, (UnivariateRealFunction) constant0, 2.0);
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double1 = pegasusSolver0.solve(964, (UnivariateRealFunction) constant0, 0.0, (double) 964, allowedSolution0);
      double double2 = 705.859991921;
      double double3 = (-1452.9550707698);
      AllowedSolution allowedSolution1 = AllowedSolution.ANY_SIDE;
      double double4 = pegasusSolver0.solve_original(964, constant0, 5233.938, 0.0, (-1452.9550707698), allowedSolution1);
      AllowedSolution allowedSolution2 = AllowedSolution.RIGHT_SIDE;
      double double5 = pegasusSolver0.solve_original(964, constant0, (-3636.43253539541), 0.0, 705.859991921, allowedSolution2);
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      pegasusSolver0.solve_original(0, constant0, Double.NaN, 1.0E-6, (-2815.22949), allowedSolution2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8021()  throws Throwable  {
    try {
      Cos cos0 = new Cos();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = regulaFalsiSolver0.solve(1321, (UnivariateRealFunction) cos0, (-7.963982740056283), (double) 1321, 241.174608, allowedSolution0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray2 = BaseSecantSolver.Method.values();
      int int0 = (-1311558416);
      Inverse inverse0 = new Inverse();
      double double1 = (-2517.3997758);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray3 = BaseSecantSolver.Method.values();
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [0, 1,321], values: [1, 0.04]
      regulaFalsiSolver0.solve_original(3, cos0, 2.3841857910019882E-8, 1321, (-0.3436628156919221), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5224()  throws Throwable  {
    try {
      double double0 = (-737.0356);
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1.7029898543501842E-8, (-737.0356), 778.97987);
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(778.97987, 2210.613, 778.97987);
      UnivariateRealFunction univariateRealFunction0 = harmonicOscillator0.derivative();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double1 = regulaFalsiSolver0.solve(333, univariateRealFunction0, 1.0E-6, (double) 333, 2210.613, allowedSolution0);
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver(333, (-737.0356), 35.35236333034772);
      int int0 = regulaFalsiSolver1.getEvaluations();
      double double2 = 0.3955185087943634;
      double double3 = 6.64580253333523E8;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      regulaFalsiSolver1.solve_original(0, univariateRealFunction0, (-931.8727147308032), 6.64580253333523E8, 1136.466, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2554()  throws Throwable  {
    try {
      int int0 = Integer.MAX_VALUE;
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(1590.609, 1136.466, (-931.8727147308032));
      UnivariateRealFunction univariateRealFunction0 = harmonicOscillator0.derivative();
      PegasusSolver pegasusSolver0 = new PegasusSolver(Integer.MAX_VALUE, (-6.787521518742122E10), Integer.MAX_VALUE);
      Atan atan0 = new Atan();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = pegasusSolver0.solve(Integer.MAX_VALUE, (UnivariateRealFunction) harmonicOscillator0, (-1166.5949822), (-599.05171), allowedSolution0);
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [2,147,483,647, 15]
      pegasusSolver0.solve_original(Integer.MAX_VALUE, atan0, Integer.MAX_VALUE, 15.0, (-931.8727147308032), allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1905()  throws Throwable  {
    try {
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(1590.609, 1136.466, (-931.8727147308032));
      UnivariateRealFunction univariateRealFunction0 = harmonicOscillator0.derivative();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver((-931.8727147308032), 3.145894820876798E-6);
      double double0 = 1.7519024462374344;
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double1 = regulaFalsiSolver0.solve(Integer.MAX_VALUE, univariateRealFunction0, 1.7519024462374344, (double) Integer.MAX_VALUE, (-1253.83078676), allowedSolution0);
      int int0 = regulaFalsiSolver0.getEvaluations();
      Logit logit0 = new Logit();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.ZERO_FRACTION_TO_DIVIDE_BY
      BaseSecantSolver.Method.valueOf("ZERO_FRACTION_TO_DIVIDE_BY");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1645()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(Integer.MAX_VALUE, (-1253.83078676), (-1253.83078676));
      int int0 = regulaFalsiSolver0.getEvaluations();
      double double0 = regulaFalsiSolver0.solve(216, (UnivariateRealFunction) harmonicOscillator0, 58.65068694393585, (double) Integer.MAX_VALUE, 3.141592653589793);
      double double1 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.ZERO_FRACTION_TO_DIVIDE_BY
      BaseSecantSolver.Method.valueOf("ZERO_FRACTION_TO_DIVIDE_BY");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1399()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(Integer.MAX_VALUE, (-1253.83078676), (-1253.83078676));
      int int0 = regulaFalsiSolver0.getEvaluations();
      double double0 = regulaFalsiSolver0.solve(216, (UnivariateRealFunction) harmonicOscillator0, 3.141592653589793, (double) 216, (double) 1979);
      double double1 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.ZERO_FRACTION_TO_DIVIDE_BY
      BaseSecantSolver.Method.valueOf("ZERO_FRACTION_TO_DIVIDE_BY");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4916()  throws Throwable  {
    try {
      Cos cos0 = new Cos();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      double double0 = regulaFalsiSolver0.solve(415, (UnivariateRealFunction) cos0, (-3063.702), 0.003, allowedSolution0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.number of successes ({0}) must be less than or equal to population size ({1})
      BaseSecantSolver.Method.valueOf("number of successes ({0}) must be less than or equal to population size ({1})");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4854()  throws Throwable  {
    try {
      Cos cos0 = new Cos();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = regulaFalsiSolver0.solve(1321, (UnivariateRealFunction) cos0, (-7.963982740056283), (double) 1321, 241.174608, allowedSolution0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray2 = BaseSecantSolver.Method.values();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-1034.257112932719));
      RegulaFalsiSolver regulaFalsiSolver2 = new RegulaFalsiSolver(0.6816364377234341);
      int int0 = 2;
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      double double1 = regulaFalsiSolver1.solve(58, (UnivariateRealFunction) cos0, 16.792855623746664, 1220.4227836459418, allowedSolution1);
      double double2 = (-4981.843194289989);
      double double3 = regulaFalsiSolver0.computeObjectiveValue(620.4645490839841);
      AllowedSolution allowedSolution2 = AllowedSolution.ANY_SIDE;
      AllowedSolution allowedSolution3 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [57.296, 0]
      regulaFalsiSolver0.solve_original(2, cos0, 57.2957763671875, 1.0E-6, (-4981.843194289989), allowedSolution3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4143()  throws Throwable  {
    try {
      Cos cos0 = new Cos();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = regulaFalsiSolver0.solve(1321, (UnivariateRealFunction) cos0, (-7.963982740056283), (double) 1321, 241.174608, allowedSolution0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray2 = BaseSecantSolver.Method.values();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver((-1034.257112932719));
      int int0 = 58;
      RegulaFalsiSolver regulaFalsiSolver2 = new RegulaFalsiSolver(0.6816364377234341);
      int int1 = 2;
      AllowedSolution allowedSolution1 = AllowedSolution.RIGHT_SIDE;
      double double1 = regulaFalsiSolver1.solve(58, (UnivariateRealFunction) cos0, 16.792855623746664, 1220.4227836459418, allowedSolution1);
      double double2 = (-4981.843194289989);
      double double3 = regulaFalsiSolver0.computeObjectiveValue(620.4645490839841);
      AllowedSolution allowedSolution2 = AllowedSolution.ANY_SIDE;
      double double4 = 57.2957763671875;
      double double5 = 1.0E-6;
      AllowedSolution allowedSolution3 = AllowedSolution.ABOVE_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
      // endpoints do not specify an interval: [57.296, 0]
      regulaFalsiSolver0.solve_original(2, cos0, 57.2957763671875, 1.0E-6, (-4981.843194289989), allowedSolution3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2074()  throws Throwable  {
    try {
      Cos cos0 = new Cos();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(20, (UnivariateRealFunction) cos0, (double) 20, 620.4645490210854, (-345.14978736), allowedSolution0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray2 = BaseSecantSolver.Method.values();
      Inverse inverse0 = new Inverse();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (20) exceeded: evaluations
      regulaFalsiSolver0.doSolve();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1003()  throws Throwable  {
    try {
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      IllinoisSolver illinoisSolver0 = new IllinoisSolver((-0.33333333333333287), (-0.33333333333333287), (-0.33333333333333287));
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator((-0.33333333333333287), (-0.982923297152725), (-0.982923297152725));
      UnivariateRealFunction univariateRealFunction0 = harmonicOscillator0.derivative();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      Tanh tanh0 = new Tanh();
      double double0 = regulaFalsiSolver1.solve(1071810766, (UnivariateRealFunction) tanh0, (-0.33333333333333287), 1024.0, (-0.33333333333333287), allowedSolution0);
      RegulaFalsiSolver regulaFalsiSolver2 = new RegulaFalsiSolver((-0.33333333333333287), 1071810766, 1536.1937893137463);
      RegulaFalsiSolver regulaFalsiSolver3 = new RegulaFalsiSolver();
      int int0 = regulaFalsiSolver3.getEvaluations();
      RegulaFalsiSolver regulaFalsiSolver4 = new RegulaFalsiSolver((-2346.0287237299));
      AllowedSolution allowedSolution1 = AllowedSolution.ANY_SIDE;
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      regulaFalsiSolver4.solve_original(0, harmonicOscillator0, 0, (-4981.843194289989), 6.64580253333523E8, allowedSolution1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21()  throws Throwable  {
    try {
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(Integer.MAX_VALUE, (-1253.83078676), (-1253.83078676));
      int int0 = regulaFalsiSolver0.getEvaluations();
      double double0 = regulaFalsiSolver0.solve(216, (UnivariateRealFunction) harmonicOscillator0, 58.65068694393585, (double) Integer.MAX_VALUE, 3.141592653589793);
      double double1 = regulaFalsiSolver0.doSolve();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.ZERO_FRACTION_TO_DIVIDE_BY
      BaseSecantSolver.Method.valueOf("ZERO_FRACTION_TO_DIVIDE_BY");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15()  throws Throwable  {
    try {
      IllinoisSolver illinoisSolver0 = new IllinoisSolver(1.7029898543501842E-8, (-737.0356), 778.97987);
      HarmonicOscillator harmonicOscillator0 = new HarmonicOscillator(778.97987, 2210.613, 778.97987);
      UnivariateRealFunction univariateRealFunction0 = harmonicOscillator0.derivative();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      AllowedSolution allowedSolution0 = AllowedSolution.LEFT_SIDE;
      double double0 = regulaFalsiSolver0.solve(333, univariateRealFunction0, 1.0E-6, (double) 333, 2210.613, allowedSolution0);
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver(333, (-737.0356), 35.35236333034772);
      int int0 = regulaFalsiSolver1.getEvaluations();
      // Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      regulaFalsiSolver1.solve_original(0, univariateRealFunction0, (-931.8727147308032), 6.64580253333523E8, 1136.466, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup3()  throws Throwable  {
    try {
      Cos cos0 = new Cos();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      AllowedSolution allowedSolution0 = AllowedSolution.ANY_SIDE;
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      double double0 = regulaFalsiSolver0.solve(1321, (UnivariateRealFunction) cos0, (-7.963982740056283), (double) 1321, 241.174608, allowedSolution0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray2 = BaseSecantSolver.Method.values();
      Inverse inverse0 = new Inverse();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray3 = BaseSecantSolver.Method.values();
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [0, 1,321], values: [1, 0.04]
      regulaFalsiSolver0.solve_original(3, cos0, 2.3841857910019882E-8, 1321, (-0.3436628156919221), allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7713()  throws Throwable  {
    try {
      Tanh tanh0 = new Tanh();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver(207, 0.0);
      int int0 = 828;
      Inverse inverse0 = new Inverse();
      Signum signum0 = new Signum();
      double double0 = (-1.0);
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      double double1 = regulaFalsiSolver0.solve(207, (UnivariateRealFunction) inverse0, (-1.0), 7.2085765320074004E283, allowedSolution0);
      regulaFalsiSolver0.incrementEvaluationCount();
      // Undeclared exception: org.apache.commons.math.exception.NoBracketingException
      // function values at endpoints do not have different signs, endpoints: [0.15, 72,085,765,320,074,004,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000,000], values: [6.675, 0]
      regulaFalsiSolver0.solve_original(1078, inverse0, 0.14982303977012634, 7.2085765320074004E283, 433.0122445799928, allowedSolution0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7581()  throws Throwable  {
    try {
      PegasusSolver pegasusSolver0 = new PegasusSolver();
      Tanh tanh0 = new Tanh();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      regulaFalsiSolver0.setup(1475, tanh0, 286.621047, 228.38293908123, (-945.04297163465));
      Tanh tanh1 = new Tanh();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      RegulaFalsiSolver regulaFalsiSolver2 = new RegulaFalsiSolver(286.621047);
      double double0 = regulaFalsiSolver0.solve(207, (UnivariateRealFunction) tanh1, (-644.331888931603), (double) 207, 0.0, allowedSolution0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.array sums to zero
      BaseSecantSolver.Method.valueOf("array sums to zero");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7059()  throws Throwable  {
    try {
      PegasusSolver pegasusSolver0 = new PegasusSolver();
      Tanh tanh0 = new Tanh();
      RegulaFalsiSolver regulaFalsiSolver0 = new RegulaFalsiSolver();
      RegulaFalsiSolver regulaFalsiSolver1 = new RegulaFalsiSolver();
      regulaFalsiSolver0.setup(1475, tanh0, 286.621047, 228.38293908123, (-945.04297163465));
      Tanh tanh1 = new Tanh();
      AllowedSolution allowedSolution0 = AllowedSolution.ABOVE_SIDE;
      RegulaFalsiSolver regulaFalsiSolver2 = new RegulaFalsiSolver(286.621047);
      double double0 = regulaFalsiSolver0.solve(207, (UnivariateRealFunction) tanh1, (-644.331888931603), 87.48, 0.0, allowedSolution0);
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values();
      BaseSecantSolver.Method[] baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values();
      // Undeclared exception: java.lang.IllegalArgumentException
      // No enum constant org.apache.commons.math.analysis.solvers.BaseSecantSolver.Method.array sums to zero
      BaseSecantSolver.Method.valueOf("array sums to zero");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}