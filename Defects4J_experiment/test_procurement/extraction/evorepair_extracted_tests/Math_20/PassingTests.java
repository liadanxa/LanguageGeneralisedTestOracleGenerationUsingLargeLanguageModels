// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.util.List;
import java.util.stream.DoubleStream;
import java.util.stream.IntStream;
import java.util.stream.LongStream;
import org.apache.commons.math3.analysis.MultivariateFunction;
import org.apache.commons.math3.analysis.interpolation.MicrosphereInterpolatingFunction;
import org.apache.commons.math3.linear.RealMatrix;
import org.apache.commons.math3.optimization.ConvergenceChecker;
import org.apache.commons.math3.optimization.GoalType;
import org.apache.commons.math3.optimization.PointValuePair;
import org.apache.commons.math3.optimization.SimplePointChecker;
import org.apache.commons.math3.optimization.SimpleValueChecker;
import org.apache.commons.math3.optimization.direct.CMAESOptimizer;
import org.apache.commons.math3.random.ISAACRandom;
import org.apache.commons.math3.random.JDKRandomGenerator;
import org.apache.commons.math3.random.MersenneTwister;
import org.apache.commons.math3.random.RandomAdaptor;
import org.apache.commons.math3.random.RandomGenerator;
import org.apache.commons.math3.random.UnitSphereRandomVectorGenerator;
import org.apache.commons.math3.random.Well1024a;
import org.apache.commons.math3.random.Well19937a;
import org.apache.commons.math3.random.Well19937c;
import org.apache.commons.math3.random.Well44497a;
import org.apache.commons.math3.random.Well44497b;
import org.apache.commons.math3.random.Well512a;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.evosuite.runtime.Random;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class PassingTests {

public void test16417()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-3518.7378859853816);
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(10, microsphereInterpolatingFunction0, goalType0, doubleArray0);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray0);
      PointValuePair pointValuePair1 = cMAESOptimizer0.optimize(1, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray0, doubleArray0, doubleArray0);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray0);
      PointValuePair pointValuePair2 = new PointValuePair(doubleArray0, (-3518.7378859853816), true);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray0);
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer0.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14068()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-3518.7378859853816);
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray0);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(10, microsphereInterpolatingFunction0, goalType0, doubleArray0);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray0);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray0);
      GoalType goalType1 = GoalType.MINIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(10, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16145()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(10, microsphereInterpolatingFunction0, goalType0, doubleArray0);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray0, (-3518.7378859853816), true);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction1 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 518, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(539, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14781()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-3518.7378859853816);
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(10, microsphereInterpolatingFunction0, goalType0, doubleArray0);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray0, (-3518.7378859853816), true);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction1 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 518, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(539, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14601()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-3518.7378859853816);
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(10, microsphereInterpolatingFunction0, goalType0, doubleArray0);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray0);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(19468382, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16011()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-3518.7378859853816);
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(10, microsphereInterpolatingFunction0, goalType0, doubleArray0);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray0);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray0);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(10, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13144()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-3518.7378859853816);
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(10, microsphereInterpolatingFunction0, goalType0, doubleArray0);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray0);
      GoalType goalType1 = GoalType.MINIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(10, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13678()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-3520.40605663518);
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(10, microsphereInterpolatingFunction0, goalType0, doubleArray0);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray0);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray0);
      GoalType goalType1 = GoalType.MINIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(10, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13406()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-3518.7378859853816);
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(10, microsphereInterpolatingFunction0, goalType0, doubleArray0);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray0);
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(461302553, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16512()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[1] = (-3518.7378859853816);
      double[][] doubleArray1 = new double[2][6];
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer();
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(2, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, unitSphereRandomVectorGenerator0);
      double[] doubleArray2 = unitSphereRandomVectorGenerator0.nextVector();
      GoalType goalType0 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.DimensionMismatchException
      // 6 != 2
      cMAESOptimizer1.optimize(10, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8544()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer(0);
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (double) 30000;
      doubleArray0[1] = (-3518.7378859853816);
      double[][] doubleArray1 = new double[2][6];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 0, 0, (UnitSphereRandomVectorGenerator) null);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer(557);
      GoalType goalType0 = GoalType.MINIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(2448, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9198()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = null;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 0, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8830()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9193()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = null;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1222, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair1 = cMAESOptimizer0.optimizeInternal(13, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9027()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9078()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = null;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8985()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = null;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8781()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8667()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = null;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(cMAESOptimizer1.DEFAULT_DIAGONALONLY, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9050()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = null;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 30000, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8929()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = 2144;
      int int2 = cMAESOptimizer0.getMaxEvaluations();
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = null;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8806()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 0;
      doubleArray0[0] = doubleArray1;
      int int1 = CMAESOptimizer.DEFAULT_MAXITERATIONS;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      Double double0 = new Double(0.0);
      Double double1 = new Double(0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(2144, microsphereInterpolatingFunction0, goalType0, doubleArray1);
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer0.optimize(30000, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray1, doubleArray1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6687()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_MAXITERATIONS;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 0;
      doubleArray0[0] = doubleArray1;
      int int1 = CMAESOptimizer.DEFAULT_DIAGONALONLY;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, (-1328), 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 30000;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1132, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray2);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list2 = cMAESOptimizer0.getStatisticsFitnessHistory();
      List<RealMatrix> list3 = cMAESOptimizer0.getStatisticsMeanHistory();
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer(0, doubleArray2);
      List<Double> list4 = cMAESOptimizer1.getStatisticsFitnessHistory();
      List<RealMatrix> list5 = cMAESOptimizer1.getStatisticsDHistory();
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 30000);
      double double2 = CMAESOptimizer.DEFAULT_STOPFITNESS;
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(11);
      List<Double> list6 = cMAESOptimizer2.getStatisticsFitnessHistory();
      CMAESOptimizer cMAESOptimizer3 = new CMAESOptimizer(0);
      List<RealMatrix> list7 = cMAESOptimizer3.getStatisticsMeanHistory();
      // Undeclared exception: org.apache.commons.math3.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (30,000)
      cMAESOptimizer1.optimize((-1224), (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8684()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray2);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8890()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair2 = new PointValuePair((double[]) null, 0);
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list2 = cMAESOptimizer1.getStatisticsFitnessHistory();
      List<RealMatrix> list3 = cMAESOptimizer1.getStatisticsDHistory();
      PointValuePair pointValuePair3 = cMAESOptimizer1.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8887()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 0;
      doubleArray0[0] = doubleArray1;
      int int1 = CMAESOptimizer.DEFAULT_MAXITERATIONS;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      Double double0 = new Double(0.0);
      Double double1 = new Double(0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(2144, microsphereInterpolatingFunction0, goalType0, doubleArray1);
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      GoalType goalType1 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair1 = cMAESOptimizer0.optimize(30000, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray1, doubleArray1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6379()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 0;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = 2144;
      int int2 = 0;
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(0);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 0, 0, unitSphereRandomVectorGenerator0);
      GoalType goalType0 = GoalType.MINIMIZE;
      double[] doubleArray3 = new double[9];
      doubleArray3[0] = (double) 30000;
      doubleArray3[1] = (double) 0;
      doubleArray3[2] = (double) 0;
      doubleArray3[3] = 0.0;
      doubleArray3[4] = (double) 0;
      doubleArray3[5] = (double) 0;
      doubleArray3[6] = 0.0;
      doubleArray3[7] = (double) 0;
      doubleArray3[8] = (double) 0;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1) exceeded: evaluations
      cMAESOptimizer0.optimize((-1), microsphereInterpolatingFunction0, goalType0, doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6355()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 0;
      doubleArray0[0] = doubleArray1;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, (-1328), 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1099, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray1);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list2 = cMAESOptimizer0.getStatisticsFitnessHistory();
      List<RealMatrix> list3 = cMAESOptimizer0.getStatisticsDHistory();
      PointValuePair pointValuePair1 = cMAESOptimizer0.doOptimize();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction1 = null;
      microsphereInterpolatingFunction1 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 32, 30000, (UnitSphereRandomVectorGenerator) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5664()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 0;
      doubleArray0[0] = doubleArray1;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, (-1328), 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1120, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray2);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list2 = cMAESOptimizer0.getStatisticsFitnessHistory();
      List<RealMatrix> list3 = cMAESOptimizer0.getStatisticsDHistory();
      PointValuePair pointValuePair1 = cMAESOptimizer0.doOptimize();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction1 = null;
      microsphereInterpolatingFunction1 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 32, 30000, (UnitSphereRandomVectorGenerator) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3930()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 0;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (-3,976) exceeded: evaluations
      cMAESOptimizer0.optimize((-3976), (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5591()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 0;
      doubleArray0[0] = doubleArray1;
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer();
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(0, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, (-3976), 2714, unitSphereRandomVectorGenerator0);
      GoalType goalType0 = GoalType.MINIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (-3,976) exceeded: evaluations
      cMAESOptimizer1.optimize((-3976), (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1391()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = CMAESOptimizer.DEFAULT_DIAGONALONLY;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      double[] doubleArray3 = new double[4];
      doubleArray3[0] = 0.42725295469015956;
      doubleArray3[1] = (double) 0;
      doubleArray3[2] = 0.0;
      doubleArray3[3] = 0.0;
      // Undeclared exception: org.apache.commons.math3.exception.DimensionMismatchException
      // 1 != 4
      microsphereInterpolatingFunction0.value(doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test960()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType0, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray2);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1382()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      ConvergenceChecker<PointValuePair> convergenceChecker0 = cMAESOptimizer0.getConvergenceChecker();
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(30000, doubleArray1, 1927, 0, true, 0, 0, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, true, convergenceChecker0);
      int int2 = 60;
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator((-2147483647));
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction1 = null;
      microsphereInterpolatingFunction1 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, (-3002), 787, unitSphereRandomVectorGenerator0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1313()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      ConvergenceChecker<PointValuePair> convergenceChecker0 = cMAESOptimizer0.getConvergenceChecker();
      GoalType goalType1 = GoalType.MINIMIZE;
      double[] doubleArray3 = new double[8];
      doubleArray3[1] = (double) 30000;
      doubleArray3[2] = (double) 1927;
      doubleArray3[3] = 0.0;
      doubleArray3[4] = 0.0;
      doubleArray3[5] = (double) 0;
      // Undeclared exception: org.apache.commons.math3.exception.DimensionMismatchException
      // 8 != 1
      cMAESOptimizer1.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray1, doubleArray1, doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test915()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test649()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      ConvergenceChecker<PointValuePair> convergenceChecker0 = cMAESOptimizer0.getConvergenceChecker();
      GoalType goalType1 = GoalType.MINIMIZE;
      double[] doubleArray3 = new double[8];
      doubleArray3[1] = (double) 30000;
      doubleArray3[2] = (double) 1927;
      doubleArray3[3] = 0.0;
      doubleArray3[4] = 0.0;
      doubleArray3[5] = (double) 0;
      doubleArray3[6] = (double) 0;
      doubleArray3[7] = (double) 0;
      // Undeclared exception: org.apache.commons.math3.exception.DimensionMismatchException
      // 1 != 8
      cMAESOptimizer1.optimize((-2675), (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray3, doubleArray1, doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair2 = new PointValuePair((double[]) null, 0);
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list2 = cMAESOptimizer1.getStatisticsFitnessHistory();
      List<RealMatrix> list3 = cMAESOptimizer1.getStatisticsDHistory();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer1.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test462()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair2 = new PointValuePair((double[]) null, 0);
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list2 = cMAESOptimizer1.getStatisticsFitnessHistory();
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(30000, microsphereInterpolatingFunction0, goalType1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test490()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      ConvergenceChecker<PointValuePair> convergenceChecker0 = cMAESOptimizer0.getConvergenceChecker();
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(30000, doubleArray1, 1927, 0, true, 0, 0, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, true, convergenceChecker0);
      GoalType goalType1 = GoalType.MINIMIZE;
      double[] doubleArray3 = new double[3];
      doubleArray3[0] = (double) 0;
      doubleArray3[1] = 0.0;
      doubleArray3[2] = 0.0;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer2.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test683()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      ConvergenceChecker<PointValuePair> convergenceChecker0 = cMAESOptimizer0.getConvergenceChecker();
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(30000, doubleArray1, 1927, 0, true, 0, 0, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, true, convergenceChecker0);
      CMAESOptimizer cMAESOptimizer3 = new CMAESOptimizer(0);
      GoalType goalType1 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair1 = cMAESOptimizer3.optimize(2211, microsphereInterpolatingFunction0, goalType1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test460()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1222, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      List<RealMatrix> list0 = cMAESOptimizer0.getStatisticsDHistory();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer1.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test942()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair2 = new PointValuePair((double[]) null, 0);
      double[] doubleArray3 = new double[1];
      doubleArray3[0] = (double) 0;
      double double3 = microsphereInterpolatingFunction0.value(doubleArray3);
      // Undeclared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // 30,000 is larger than the maximum (0)
      cMAESOptimizer0.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1546()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal((-393), microsphereInterpolatingFunction0, goalType0, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1616()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      ConvergenceChecker<PointValuePair> convergenceChecker0 = cMAESOptimizer0.getConvergenceChecker();
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(30000, doubleArray1, 1927, 0, true, 0, 0, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, true, convergenceChecker0);
      CMAESOptimizer cMAESOptimizer3 = new CMAESOptimizer(0);
      GoalType goalType1 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair1 = cMAESOptimizer3.optimize(2211, microsphereInterpolatingFunction0, goalType1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1292()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(30000, microsphereInterpolatingFunction0, goalType1, doubleArray2);
      PointValuePair pointValuePair1 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1063()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      int int2 = 1927;
      ConvergenceChecker<PointValuePair> convergenceChecker0 = cMAESOptimizer0.getConvergenceChecker();
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(cMAESOptimizer1.DEFAULT_MAXITERATIONS, doubleArray0[0], int2, cMAESOptimizer1.DEFAULT_CHECKFEASABLECOUNT, cMAESOptimizer0.DEFAULT_ISACTIVECMA, int0, int1, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, cMAESOptimizer0.DEFAULT_ISACTIVECMA, convergenceChecker0);
      CMAESOptimizer cMAESOptimizer3 = new CMAESOptimizer(cMAESOptimizer2.DEFAULT_DIAGONALONLY);
      int int3 = 2211;
      GoalType goalType1 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair1 = cMAESOptimizer3.optimize(int3, microsphereInterpolatingFunction0, goalType1, doubleArray0[0]);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test928()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(0, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR);
      int int1 = 0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, (-503), 0, unitSphereRandomVectorGenerator0);
      double double0 = new Double(0.0);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer(30000);
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      int int2 = 1757;
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(1304, doubleArray1, (-1670), (-80.9), false, 0, 1757, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR, true);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MathUnsupportedOperationException
      // unsupported operation
      cMAESOptimizer2.optimize(1073746838, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray2, (double[]) null, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test475()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(0, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 0, 0, (UnitSphereRandomVectorGenerator) null);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(2224, microsphereInterpolatingFunction0, goalType0, doubleArray2);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer0.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test200()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer1.optimize(1606, microsphereInterpolatingFunction0, goalType0, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1222, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1182()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator((-1491506975));
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 30000, 0, unitSphereRandomVectorGenerator0);
      GoalType goalType0 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer0.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4693()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = CMAESOptimizer.DEFAULT_STOPFITNESS;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MINIMIZE;
      double[] doubleArray3 = new double[1];
      doubleArray3[0] = (double) 0;
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(943, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray3, doubleArray3, doubleArray1);
      double[] doubleArray4 = new double[9];
      doubleArray4[0] = (double) 0;
      doubleArray4[1] = (-1794.1);
      doubleArray4[2] = (double) 1986;
      doubleArray4[5] = (double) 1986;
      doubleArray4[4] = (double) 0;
      doubleArray4[5] = (double) 0;
      doubleArray4[6] = (double) 0;
      doubleArray4[7] = 0.0;
      doubleArray4[4] = 0.0;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType0, doubleArray4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4315()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 4987;
      doubleArray0[1] = (double) 4987;
      doubleArray0[2] = (double) 4987;
      doubleArray0[3] = (double) 4987;
      doubleArray0[4] = (double) 4987;
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      double[][] doubleArray1 = new double[6][8];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      doubleArray1[2] = doubleArray0;
      doubleArray1[3] = doubleArray0;
      doubleArray1[4] = doubleArray0;
      doubleArray1[5] = doubleArray0;
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(0, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, 590, 0, unitSphereRandomVectorGenerator0);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray0);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray0);
      GoalType goalType0 = GoalType.MINIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.MaxCountExceededException
      // illegal state: convergence failed
      cMAESOptimizer0.optimize(4987, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5512()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 0;
      intArray0[3] = 3617;
      intArray0[4] = 3617;
      intArray0[5] = 30000;
      intArray0[6] = 0;
      Well512a well512a0 = new Well512a(intArray0);
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator((-603748991), well512a0);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, (-1043192562), 0, unitSphereRandomVectorGenerator0);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(3617, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer0.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4333()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer1.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2044()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      double[] doubleArray3 = new double[8];
      doubleArray3[1] = (double) 30000;
      doubleArray3[2] = 0.0;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray2);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray3, 1767.1);
      List<RealMatrix> list0 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list1 = cMAESOptimizer0.getStatisticsFitnessHistory();
      List<RealMatrix> list2 = cMAESOptimizer0.getStatisticsDHistory();
      PointValuePair pointValuePair2 = cMAESOptimizer0.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2428()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4756()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int[] intArray0 = new int[0];
      Well512a well512a0 = new Well512a(intArray0);
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(3617, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, (-1031), 0, unitSphereRandomVectorGenerator0);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(71802575, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = cMAESOptimizer0.doOptimize();
      List<Double> list0 = cMAESOptimizer0.getStatisticsSigmaHistory();
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsDHistory();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer0.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5142()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 32, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray2);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer(0);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MINIMIZE;
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer((-3158), doubleArray1, 30000, 0.0, true, 2, 528, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR, true);
      PointValuePair pointValuePair0 = cMAESOptimizer2.optimize(30000, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5365()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      Double double1 = new Double(0);
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1222, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair1 = cMAESOptimizer0.optimizeInternal(13, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5246()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 30000, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray2);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray2);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray2);
      int int0 = 21;
      double double3 = microsphereInterpolatingFunction0.value(doubleArray1);
      int int1 = (-1441234965);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(21, microsphereInterpolatingFunction0, goalType0, doubleArray2);
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,441,234,965) exceeded: evaluations
      cMAESOptimizer0.optimize((-1441234965), (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray2, doubleArray2, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4023()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 30000, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray2);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray2);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray2);
      int int0 = 21;
      double double3 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(21, microsphereInterpolatingFunction0, goalType0, doubleArray2);
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (-1,441,234,965) exceeded: evaluations
      cMAESOptimizer0.optimize((-1441234965), (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray2, doubleArray2, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test954()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer0.optimize(1222, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test817()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1222, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      double double2 = CMAESOptimizer.DEFAULT_STOPFITNESS;
      GoalType goalType1 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair1 = cMAESOptimizer0.optimizeInternal(13, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4198()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      int int1 = cMAESOptimizer0.getEvaluations();
      doubleArray2[0] = (double) 0;
      int int2 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      Double double3 = new Double(0);
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer1.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4000()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      double[] doubleArray2 = new double[1];
      int int2 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      double[] doubleArray3 = new double[4];
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double3 = microsphereInterpolatingFunction0.value(doubleArray2);
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(5223, doubleArray3, 0, 1289.24139737, true, (-3010), 39, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, true, (ConvergenceChecker<PointValuePair>) null);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.DimensionMismatchException
      // 4 != 1
      cMAESOptimizer2.optimize(5223, microsphereInterpolatingFunction0, goalType1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2861()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer0.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, (double[]) null, (double[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test640()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2877()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int2 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      double[] doubleArray3 = new double[4];
      doubleArray3[0] = (double) 30000;
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double3 = microsphereInterpolatingFunction0.value(doubleArray2);
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(5223, doubleArray3, 0, 1289.24139737, true, 30000, 39, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, true, (ConvergenceChecker<PointValuePair>) null);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.DimensionMismatchException
      // 4 != 1
      cMAESOptimizer2.optimize(2, microsphereInterpolatingFunction0, goalType1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3286()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      int int1 = cMAESOptimizer0.getEvaluations();
      doubleArray2[0] = (double) 0;
      int int2 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair2 = new PointValuePair((double[]) null, 0);
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list2 = cMAESOptimizer1.getStatisticsFitnessHistory();
      List<RealMatrix> list3 = cMAESOptimizer1.getStatisticsDHistory();
      PointValuePair pointValuePair3 = cMAESOptimizer1.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4340()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer0.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, (double[]) null, (double[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4088()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double3 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer0.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, (double[]) null, (double[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4630()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      int int1 = cMAESOptimizer0.getEvaluations();
      doubleArray2[0] = (double) 0;
      int int2 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = CMAESOptimizer.DEFAULT_STOPFITNESS;
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4145()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray2);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(3779, microsphereInterpolatingFunction0, goalType0, doubleArray2);
      GoalType goalType1 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray2);
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(0, doubleArray2, 0, 1.7976931348623157E308, true, 656, 0, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, true, (ConvergenceChecker<PointValuePair>) null);
      PointValuePair pointValuePair1 = cMAESOptimizer2.optimize(2643, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray1, doubleArray1, doubleArray1);
      int int2 = 791;
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(984);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction1 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 656, 791, unitSphereRandomVectorGenerator0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2070()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int2 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      double[] doubleArray3 = new double[4];
      doubleArray3[0] = (double) 30000;
      doubleArray3[1] = 1.3;
      doubleArray3[2] = (-534.70211283004);
      doubleArray3[3] = 0.0;
      int[] intArray0 = new int[4];
      intArray0[0] = 0;
      intArray0[1] = 0;
      intArray0[2] = 2;
      intArray0[3] = 0;
      Well44497a well44497a0 = new Well44497a(intArray0);
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(0, well44497a0);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction1 = null;
      microsphereInterpolatingFunction1 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray3, 0, 2, unitSphereRandomVectorGenerator0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1253()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4248()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray2);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double3 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer1.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9_dup1()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1222, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair1 = cMAESOptimizer0.optimizeInternal(13, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2822()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      Double double0 = new Double(0.0);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray2);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer1.optimize(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2174()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2856()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray1, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2597()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int2 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(89);
      GoalType goalType1 = GoalType.MINIMIZE;
      double double3 = microsphereInterpolatingFunction0.value(doubleArray2);
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (-629) exceeded: evaluations
      cMAESOptimizer1.optimize((-629), (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray1, doubleArray1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2485()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(89);
      GoalType goalType1 = GoalType.MINIMIZE;
      double double3 = microsphereInterpolatingFunction0.value(doubleArray2);
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (-629) exceeded: evaluations
      cMAESOptimizer1.optimize((-629), (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray1, doubleArray1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1729()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = 0.0;
      doubleArray0[1] = (double) 6;
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer((-576));
      double[][] doubleArray1 = new double[2][9];
      doubleArray1[0] = doubleArray0;
      doubleArray1[1] = doubleArray0;
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(0, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR);
      double[] doubleArray2 = unitSphereRandomVectorGenerator0.nextVector();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray1, doubleArray0, (-874), 1163, unitSphereRandomVectorGenerator0);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray0);
      SimpleValueChecker simpleValueChecker0 = new SimpleValueChecker((-67108865), 0.2);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer(0, doubleArray0, 1221, 148.1189126306184, false, (-576), (-2869), cMAESOptimizer0.DEFAULT_RANDOMGENERATOR, true, simpleValueChecker0);
      GoalType goalType0 = GoalType.MINIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (-444) exceeded: evaluations
      cMAESOptimizer0.optimize((-444), (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray0, doubleArray0, doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1671()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test948()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair2 = new PointValuePair((double[]) null, 0);
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list2 = cMAESOptimizer1.getStatisticsFitnessHistory();
      List<RealMatrix> list3 = cMAESOptimizer1.getStatisticsDHistory();
      PointValuePair pointValuePair3 = new PointValuePair(doubleArray2, 0.0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2009()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(1222, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      SimplePointChecker<PointValuePair> simplePointChecker0 = new SimplePointChecker<PointValuePair>(0, 0);
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(0, doubleArray1, 30000, 0.3337431686453777, true, 1107, 137, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, false, simplePointChecker0);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.OutOfRangeException
      // 30,000 out of [0, 0] range
      cMAESOptimizer2.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray1, doubleArray1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3161()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MINIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer0.optimizeInternal(0, microsphereInterpolatingFunction0, goalType1, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test544()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = CMAESOptimizer.DEFAULT_MAXITERATIONS;
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = CMAESOptimizer.DEFAULT_STOPFITNESS;
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      GoalType goalType1 = GoalType.MAXIMIZE;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer1.optimizeInternal(30000, microsphereInterpolatingFunction0, goalType1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36_dup1()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, 0);
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      PointValuePair pointValuePair2 = new PointValuePair((double[]) null, 0);
      List<RealMatrix> list1 = cMAESOptimizer0.getStatisticsMeanHistory();
      List<Double> list2 = cMAESOptimizer1.getStatisticsFitnessHistory();
      List<RealMatrix> list3 = cMAESOptimizer1.getStatisticsDHistory();
      PointValuePair pointValuePair3 = cMAESOptimizer1.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15_dup1()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MINIMIZE;
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      cMAESOptimizer1.optimize(570, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1118()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 30000, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (0) exceeded: evaluations
      cMAESOptimizer0.optimize(0, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2473()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      int int0 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray1, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer((-1280947704));
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer1.optimize(30000, microsphereInterpolatingFunction0, goalType0, doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer0.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1819()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer(0);
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      UnitSphereRandomVectorGenerator unitSphereRandomVectorGenerator0 = new UnitSphereRandomVectorGenerator(476, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR);
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 1180, 0, unitSphereRandomVectorGenerator0);
      GoalType goalType0 = GoalType.MINIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(30000, microsphereInterpolatingFunction0, goalType0, doubleArray1);
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer();
      PointValuePair pointValuePair1 = cMAESOptimizer0.doOptimize();
      double[] doubleArray3 = null;
      int int0 = 954;
      int int1 = 3983;
      CMAESOptimizer cMAESOptimizer3 = new CMAESOptimizer(cMAESOptimizer1.DEFAULT_CHECKFEASABLECOUNT, doubleArray3, int0, cMAESOptimizer0.DEFAULT_CHECKFEASABLECOUNT, cMAESOptimizer0.DEFAULT_ISACTIVECMA, int1, int1, cMAESOptimizer0.DEFAULT_RANDOMGENERATOR, cMAESOptimizer2.DEFAULT_ISACTIVECMA);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      cMAESOptimizer3.doOptimize();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2561()  throws Throwable  {
    try {
      CMAESOptimizer cMAESOptimizer0 = new CMAESOptimizer();
      int int0 = CMAESOptimizer.DEFAULT_CHECKFEASABLECOUNT;
      double[][] doubleArray0 = new double[1][7];
      double[] doubleArray1 = new double[1];
      doubleArray1[0] = (double) 30000;
      doubleArray0[0] = doubleArray1;
      double[] doubleArray2 = new double[1];
      doubleArray2[0] = (double) 0;
      int int1 = cMAESOptimizer0.getMaxEvaluations();
      MicrosphereInterpolatingFunction microsphereInterpolatingFunction0 = new MicrosphereInterpolatingFunction(doubleArray0, doubleArray2, 2144, 0, (UnitSphereRandomVectorGenerator) null);
      double double0 = microsphereInterpolatingFunction0.value(doubleArray1);
      double double1 = microsphereInterpolatingFunction0.value(doubleArray1);
      CMAESOptimizer cMAESOptimizer1 = new CMAESOptimizer(0);
      double double2 = microsphereInterpolatingFunction0.value(doubleArray1);
      GoalType goalType0 = GoalType.MAXIMIZE;
      PointValuePair pointValuePair0 = cMAESOptimizer0.optimize(30000, (MultivariateFunction) microsphereInterpolatingFunction0, goalType0, doubleArray1, doubleArray2, doubleArray1);
      PointValuePair pointValuePair1 = new PointValuePair(doubleArray1, (-592.8));
      List<Double> list0 = cMAESOptimizer0.getStatisticsFitnessHistory();
      Well44497b well44497b0 = new Well44497b();
      SimpleValueChecker simpleValueChecker0 = new SimpleValueChecker((-1685), 0.0);
      CMAESOptimizer cMAESOptimizer2 = new CMAESOptimizer(30000, doubleArray1, 175, 0.0, true, (-9226), 30000, cMAESOptimizer1.DEFAULT_RANDOMGENERATOR, true, simpleValueChecker0);
      GoalType goalType1 = GoalType.MINIMIZE;
      // Undeclared exception: org.apache.commons.math3.exception.TooManyEvaluationsException
      // illegal state: maximal count (-882) exceeded: evaluations
      cMAESOptimizer0.optimize((-882), (MultivariateFunction) microsphereInterpolatingFunction0, goalType1, doubleArray1, doubleArray1, doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}