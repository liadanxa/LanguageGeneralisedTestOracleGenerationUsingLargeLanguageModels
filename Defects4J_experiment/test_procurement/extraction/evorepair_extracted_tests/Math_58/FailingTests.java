// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.util.stream.LongStream;
import org.apache.commons.math.analysis.ParametricUnivariateRealFunction;
import org.apache.commons.math.analysis.function.Gaussian;
import org.apache.commons.math.analysis.function.HarmonicOscillator;
import org.apache.commons.math.linear.Array2DRowRealMatrix;
import org.apache.commons.math.linear.BlockRealMatrix;
import org.apache.commons.math.linear.OpenMapRealMatrix;
import org.apache.commons.math.linear.RealMatrix;
import org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer;
import org.apache.commons.math.optimization.MultiStartDifferentiableMultivariateVectorialOptimizer;
import org.apache.commons.math.optimization.fitting.GaussianFitter;
import org.apache.commons.math.optimization.fitting.WeightedObservedPoint;
import org.apache.commons.math.random.CorrelatedRandomVectorGenerator;
import org.apache.commons.math.random.GaussianRandomGenerator;
import org.apache.commons.math.random.JDKRandomGenerator;
import org.apache.commons.math.random.MersenneTwister;
import org.apache.commons.math.random.NormalizedRandomGenerator;
import org.apache.commons.math.random.RandomAdaptor;
import org.apache.commons.math.random.RandomGenerator;
import org.apache.commons.math.random.RandomVectorGenerator;
import org.apache.commons.math.random.UncorrelatedRandomVectorGenerator;
import org.apache.commons.math.random.UniformRandomGenerator;
import org.apache.commons.math.random.UnitSphereRandomVectorGenerator;
import org.apache.commons.math.random.Well1024a;
import org.apache.commons.math.random.Well19937a;
import org.apache.commons.math.random.Well19937c;
import org.apache.commons.math.random.Well44497a;
import org.apache.commons.math.random.Well44497b;
import org.apache.commons.math.random.Well512a;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.evosuite.runtime.Random;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test2742()  throws Throwable  {
    try {
      DifferentiableMultivariateVectorialOptimizer differentiableMultivariateVectorialOptimizer0 = null;
      double double0 = (-103.63958);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      double double1 = (-646.78145);
      gaussianFitter0.addObservedPoint((-103.63958), (-2168.306340483), (-646.78145));
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(879.062, 9.0, (-909.71073299693));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-619.4114560889717), (-909.71073299693), 879.062);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(879.062, (-619.4114560889717), (-808.1615));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1107()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      gaussianFitter0.addObservedPoint((-103.63958), (-2168.306340483), (-646.78145));
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(879.062, 9.0, (-909.71073299693));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-619.4114560889717), (-909.71073299693), 879.062);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(879.062, (-619.4114560889717), (-808.1615));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3198()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1055.1189249561), 1.0, 12.0);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      weightedObservedPointArray0[2] = weightedObservedPoint0;
      weightedObservedPointArray0[3] = weightedObservedPoint0;
      weightedObservedPointArray0[4] = weightedObservedPoint0;
      weightedObservedPointArray0[5] = weightedObservedPoint0;
      weightedObservedPointArray0[6] = weightedObservedPoint0;
      weightedObservedPointArray0[7] = weightedObservedPoint0;
      weightedObservedPointArray0[8] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(4455.0, 2235.0423292785, 1.125);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2701()  throws Throwable  {
    try {
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 946.57041227911, 946.57041227911);
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2272.2596, 2272.2596, 2272.2596);
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1692.34, 1692.34, 0.0);
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 1692.34);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[8];
      weightedObservedPointArray0[0] = weightedObservedPoint3;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      weightedObservedPointArray0[2] = weightedObservedPoint0;
      weightedObservedPointArray0[3] = weightedObservedPoint0;
      weightedObservedPointArray0[4] = weightedObservedPoint0;
      weightedObservedPointArray0[5] = weightedObservedPoint2;
      weightedObservedPointArray0[6] = weightedObservedPoint2;
      weightedObservedPointArray0[7] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(2272.2596, 1.0, (-2247.26));
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1522()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[7];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(769.36785796863, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 0.0, 2108.351713);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      weightedObservedPointArray0[3] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1534.50651302), Double.NEGATIVE_INFINITY, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint3;
      weightedObservedPointArray0[5] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-516.6983867276), 0.0);
      weightedObservedPointArray0[6] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1733()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[7];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(769.36785796863, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 0.0, 2108.351713);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      weightedObservedPointArray0[3] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1534.50651302), 0.0, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint3;
      weightedObservedPointArray0[5] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-516.6983867276), 0.0);
      weightedObservedPointArray0[6] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1470()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2006.8404198, 2006.8404198, 2006.8404198);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2006.8404198, 2006.8404198, (-4937.3));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-2205.8245819512003), (-2205.8245819512003), 2.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 6.283185307179586);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2152()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-112.5625), (-112.5625));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-112.5625), 1.1102230246251565E-14);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1766.6877233991152, 0.0, (-2247.26));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test311()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[7];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2.0, 1235.645216016, 2.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2.0, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(734.05593611855, 1235.645216016, 1235.645216016);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-818.4489248), 83.813138548096, 2910.21044781999);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1354.05, 1.0E-12, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(83.813138548096, Double.NEGATIVE_INFINITY, 1354.05);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(4.034, (-818.4489248), 1012.6131467);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3781()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      HarmonicOscillator.Parametric harmonicOscillator_Parametric0 = new HarmonicOscillator.Parametric();
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 2737;
      doubleArray0[1] = (double) 2737;
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1872.7, 2737.0, 1847.34);
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2737, 420.6328752499, 2737);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      weightedObservedPointArray0[3] = weightedObservedPoint0;
      weightedObservedPointArray0[4] = weightedObservedPoint1;
      weightedObservedPointArray0[5] = weightedObservedPoint0;
      weightedObservedPointArray0[6] = weightedObservedPoint1;
      weightedObservedPointArray0[7] = weightedObservedPoint0;
      weightedObservedPointArray0[8] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter1 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter1.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2510()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-28.91312658929959), (-28.91312658929959), 15.9129);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(3804.0, 1872.7, 15.912907005482);
      weightedObservedPointArray0[3] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 3804.0, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4399()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      HarmonicOscillator.Parametric harmonicOscillator_Parametric0 = new HarmonicOscillator.Parametric();
      double[] doubleArray0 = new double[6];
      doubleArray0[0] = (double) 524;
      doubleArray0[1] = (double) 524;
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1872.7, 524.0, 1847.34);
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(524, 420.6328752499, 524);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      weightedObservedPointArray0[3] = weightedObservedPoint0;
      weightedObservedPointArray0[4] = weightedObservedPoint1;
      weightedObservedPointArray0[5] = weightedObservedPoint0;
      weightedObservedPointArray0[6] = weightedObservedPoint1;
      weightedObservedPointArray0[7] = weightedObservedPoint0;
      weightedObservedPointArray0[8] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter1 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter1.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3960()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[8];
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      weightedObservedPointArray0[2] = weightedObservedPoint0;
      weightedObservedPointArray0[3] = weightedObservedPoint0;
      weightedObservedPointArray0[4] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(77.093, (-703.0), 77.093);
      weightedObservedPointArray0[5] = weightedObservedPoint1;
      weightedObservedPointArray0[6] = weightedObservedPoint0;
      weightedObservedPointArray0[7] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2538()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 15.912907005482);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(15.912907005482, 1872.7, 15.912907005482);
      weightedObservedPointArray0[3] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1873()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 2746.6450974187, (-771.0821108481726));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, (-771.0821108481726), 2746.6450974187);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-1669.1), (-771.0821108481726), 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4045()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 2746.6450974187, (-771.0821108481726));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, (-771.0821108481726), 2746.6450974187);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-1669.1), (-771.0821108481726), 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4479()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      HarmonicOscillator.Parametric harmonicOscillator_Parametric0 = new HarmonicOscillator.Parametric();
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = (double) 2737;
      doubleArray0[1] = (double) 2737;
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1872.7, 2737.0, 1847.34);
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2737, 420.6328752499, 2737);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      weightedObservedPointArray0[3] = weightedObservedPoint0;
      weightedObservedPointArray0[4] = weightedObservedPoint1;
      weightedObservedPointArray0[5] = weightedObservedPoint0;
      weightedObservedPointArray0[6] = weightedObservedPoint1;
      weightedObservedPointArray0[7] = weightedObservedPoint0;
      weightedObservedPointArray0[8] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter1 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter1.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test311_dup1()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1895.551, 1895.551, 2244.22670176435);
      double double0 = (-2622.8644);
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2244.22670176435, (-2622.8644), 811.21780558716);
      double double1 = 0.0;
      double double2 = 259.2285722;
      double double3 = 7.956453502741;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(259.2285722, 0.0, 7.956453502741);
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[3];
      weightedObservedPointArray1[0] = weightedObservedPoint1;
      weightedObservedPointArray1[1] = weightedObservedPoint0;
      weightedObservedPointArray1[2] = weightedObservedPoint1;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray1);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2008()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(3764.94024765886, 3764.94024765886, 3764.94024765886);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1455.0), (-1455.0), (-440.187794393726));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(2912.8353, (-1159.8326368823), (-1159.8326368823));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(3764.94024765886, (-440.187794393726), 1075.56);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, 2912.8353, (-1.0));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(3764.94024765886, 706.98531148, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint((-440.187794393726), (-1159.8326368823), (-1455.0));
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint((-440.187794393726), (-440.187794393726), 2636.9882);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(1075.56, (-1159.8326368823), 0.0);
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      gaussianFitter0.addObservedPoint(weightedObservedPoint5);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 1 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2525()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-385.120020723), (-385.120020723), 0.6299605249474366);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1832.74619), (-33.47044571), 0.6299605249474366);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1.0, 1834.0, (-33.47044571));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.6299605249474366, 4348.834854245, 2636.9882);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2839()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-5.520728202671479), (-5.520728202671479), (-5.520728202671479));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-5.520728202671479), 193.13, 1473.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 1149.0537, 1149.0537);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(193.13, 0.0, Double.NaN);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2321()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[8];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(525.8677, 525.8677, 525.8677);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2.0, 3160.42302572, 3160.42302572);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(3160.42302572, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(1652.57745852568, 573.4543, 1652.57745852568);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(818.679, Double.NEGATIVE_INFINITY, 1.9699272335463627E-8);
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(573.4543, Double.POSITIVE_INFINITY, 0.0);
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[6];
      weightedObservedPointArray1[0] = weightedObservedPoint3;
      weightedObservedPointArray1[1] = weightedObservedPoint2;
      weightedObservedPointArray1[2] = weightedObservedPoint2;
      weightedObservedPointArray1[3] = weightedObservedPoint4;
      weightedObservedPointArray1[4] = weightedObservedPoint4;
      weightedObservedPointArray1[5] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray1);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray1);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser1.guess();
      DifferentiableMultivariateVectorialOptimizer differentiableMultivariateVectorialOptimizer0 = null;
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2001()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[8];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-590.4357376058371), 0.0, 1566.42623711);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1566.42623711, (-930.3181541043512), (-1796.9707718));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-2164.0), (-590.4357376058371), (-590.4357376058371));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-2164.0), 1566.42623711, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1566.42623711, 0.0, (-590.4357376058371));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(1566.42623711, (-590.4357376058371), 1292.577327373);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint((-310.0), 0.0, (-590.4357376058371));
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(0.0, 1566.42623711, 2667.59434);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      gaussianFitter0.addObservedPoint(weightedObservedPoint5);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 1 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1390()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-2629.74950099), (-1364.88), (-33.47044571));
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[7];
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      weightedObservedPointArray0[2] = weightedObservedPoint0;
      weightedObservedPointArray0[3] = weightedObservedPoint0;
      weightedObservedPointArray0[4] = weightedObservedPoint0;
      weightedObservedPointArray0[5] = weightedObservedPoint0;
      weightedObservedPointArray0[6] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter1 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test94()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-153.95329474643), (-102.65), (-153.95329474643));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, (-420.139), (-102.65));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint[] weightedObservedPointArray1 = gaussianFitter0.getObservations();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1.0), (-1.0), (-1.0));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1.0), (-1.0), (-2308.15));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-2308.15), (-2308.15), (-3678.97853));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-2308.15), (-1.0), (-2308.15));
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-3351.0), (-489.838860288), 1.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(1700.9466491455714, 1.0, 6.283185307179586);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[9];
      weightedObservedPointArray1[0] = weightedObservedPoint1;
      weightedObservedPointArray1[1] = weightedObservedPoint5;
      weightedObservedPointArray1[2] = weightedObservedPoint2;
      weightedObservedPointArray1[3] = weightedObservedPoint1;
      weightedObservedPointArray1[4] = weightedObservedPoint3;
      weightedObservedPointArray1[5] = weightedObservedPoint2;
      weightedObservedPointArray1[6] = weightedObservedPoint4;
      weightedObservedPointArray1[7] = weightedObservedPoint5;
      weightedObservedPointArray1[8] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray1);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2447()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1.0), (-1.0), (-1.0));
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1.0), (-1.0), (-1.0));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      weightedObservedPointArray0[2] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4068()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.3778550901305429, 0.3778550901305429, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.3778550901305429, 0.3778550901305429, 0.3778550901305429);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(947.461365666742, 0.3778550901305429, 947.461365666742);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1431.34638), 947.461365666742, 1652.323712);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867));
      weightedObservedPointArray0[4] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3925()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.3778550901305429, 0.3778550901305429, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.3778550901305429, 0.3778550901305429, 0.3778550901305429);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(947.461365666742, 0.3778550901305429, 947.461365666742);
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1431.34638), 947.461365666742, 1652.323712);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867));
      weightedObservedPointArray0[4] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3829()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(947.461365666742, 0.0, 947.461365666742);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1431.34638), 947.461365666742, 1652.323712);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      weightedObservedPointArray0[4] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3119()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(947.461365666742, 0.0, 947.461365666742);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1431.34638), 947.461365666742, 1652.323712);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3061()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      weightedObservedPointArray0[2] = weightedObservedPoint0;
      weightedObservedPointArray0[3] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867));
      weightedObservedPointArray0[4] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1579()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1431.34638), 0.0, 1652.323712);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4272()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2901.8350055744, (-1597.2309), 2901.8350055744);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1691.693191667, 0.07490822288864472, 1.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.07490822288864472, 1090.842194, (-3096.99178727737));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-3096.99178727737), (-1228.18708), 1.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-451.1485453204), 1090.842194, (-3861.9116));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4067()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      weightedObservedPointArray0[2] = weightedObservedPoint0;
      weightedObservedPointArray0[3] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867));
      weightedObservedPointArray0[4] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      DifferentiableMultivariateVectorialOptimizer differentiableMultivariateVectorialOptimizer0 = null;
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, (-32.9076874636137));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 2319.15, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1030.47853839251), Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3235()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 648.79725, 648.79725);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 648.79725, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser3.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser4 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray4 = gaussianFitter_ParameterGuesser3.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      double[] doubleArray5 = gaussianFitter_ParameterGuesser2.guess();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3099()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 648.79725, 648.79725);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 648.79725, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser4 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser3.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3026()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 648.79725, 648.79725);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 648.79725, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser3.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser4 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser3.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1229()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 648.79725, 648.79725);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 648.79725, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser4 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser3.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1221()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 648.79725, 648.79725);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 648.79725, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser3.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser4 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser3.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      double[] doubleArray4 = gaussianFitter_ParameterGuesser2.guess();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1305()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      double[] doubleArray0 = new double[8];
      gaussianFitter0.clearObservations();
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.08713622391223907, 9.140260083262505E-9, 9.140260083262505E-9);
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.08713622391223907, 359.6862596696413, 0.08713622391223907);
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 1.0E-12, (-4074.419443788));
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      weightedObservedPointArray0[0] = weightedObservedPoint2;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      weightedObservedPointArray0[3] = weightedObservedPoint2;
      weightedObservedPointArray0[4] = weightedObservedPoint0;
      weightedObservedPointArray0[5] = weightedObservedPoint0;
      weightedObservedPointArray0[6] = weightedObservedPoint0;
      weightedObservedPointArray0[7] = weightedObservedPoint1;
      weightedObservedPointArray0[8] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3397()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1327.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-620.7084839103), (-2.0), (-620.7084839103));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 2012.8111986512, 2012.8111986512);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-620.7084839103), 2012.8111986512, 1.0E-12);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray5 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray6 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray7 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray8 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2060()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1327.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-620.7084839103), (-2.0), (-620.7084839103));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 2012.8111986512, 2012.8111986512);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-620.7084839103), 2012.8111986512, 1.0E-12);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray5 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray6 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray7 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3501()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.7853981633974483, 0.7853981633974483, 0.7853981633974483);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.003, 0.003, 0.7853981633974483);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.003, 0.003, 0.003);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.7853981633974483, 0.003, 0.7853981633974483);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2553()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 648.79725, 648.79725);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 648.79725, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      weightedObservedPointArray0[4] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565));
      weightedObservedPointArray0[5] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1843()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      gaussianFitter0.clearObservations();
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.08713622391223907, 9.140260083262505E-9, 9.140260083262505E-9);
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.08713622391223907, 359.6862596696413, 0.08713622391223907);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      weightedObservedPointArray0[3] = weightedObservedPoint1;
      weightedObservedPointArray0[4] = weightedObservedPoint0;
      weightedObservedPointArray0[5] = weightedObservedPoint0;
      weightedObservedPointArray0[6] = weightedObservedPoint0;
      weightedObservedPointArray0[7] = weightedObservedPoint1;
      weightedObservedPointArray0[8] = weightedObservedPoint1;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3078()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2.0, 2.0, 2.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 1232.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 2.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-1687.021338460995), 2.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(2.0, 0.4464687941976651, 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray4 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray5 = gaussianFitter_ParameterGuesser0.guess();
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[5];
      double[] doubleArray6 = gaussianFitter_ParameterGuesser2.guess();
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(2.0, 0.0, 0.4464687941976651);
      weightedObservedPointArray1[0] = weightedObservedPoint6;
      double[] doubleArray7 = gaussianFitter_ParameterGuesser2.guess();
      double[] doubleArray8 = gaussianFitter_ParameterGuesser2.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2756()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2.0, 2.0, 2.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 1232.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 2.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-1687.021338460995), 2.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(2.0, 0.0, 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray5 = gaussianFitter_ParameterGuesser2.guess();
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(2.0, 0.0, 0.0);
      double[] doubleArray6 = gaussianFitter_ParameterGuesser2.guess();
      double[] doubleArray7 = gaussianFitter_ParameterGuesser2.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2562()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2.0, 2.0, 2.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 1232.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 2.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-1687.021338460995), 2.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(2.0, 0.0, 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[5];
      double[] doubleArray5 = gaussianFitter_ParameterGuesser2.guess();
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(2.0, 0.0, 0.0);
      weightedObservedPointArray1[0] = weightedObservedPoint6;
      double[] doubleArray6 = gaussianFitter_ParameterGuesser2.guess();
      double[] doubleArray7 = gaussianFitter_ParameterGuesser2.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2331()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2.0, 2.0, 2.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 1232.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 2.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-1687.021338460995), 2.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(2.0, 0.0, 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(2.0, 0.0, 0.0);
      weightedObservedPointArray1[0] = weightedObservedPoint6;
      double[] doubleArray5 = gaussianFitter_ParameterGuesser2.guess();
      double[] doubleArray6 = gaussianFitter_ParameterGuesser2.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test764()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2.0, 2.0, 2.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 1232.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, 2.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-1687.021338460995), 2.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(2.0, 0.0, 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(2.0, 0.0, 0.0);
      weightedObservedPointArray1[0] = weightedObservedPoint6;
      double[] doubleArray4 = gaussianFitter_ParameterGuesser2.guess();
      double[] doubleArray5 = gaussianFitter_ParameterGuesser2.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test305()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 1028.0758837614312, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 1.0, 0.5);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1.0, 0.0, 1028.0758837614312);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 2208.41763580461, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2618()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[7];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1867.2837719282452, 3258.684444, 1867.2837719282452);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-520.8619525946), 1046.5966, 1046.5966);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-1255.3828072), 1046.5966, (-520.8619525946));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-520.8619525946), 3258.684444, (-520.8619525946));
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1288.119353, (-1392.86583318), (-1392.86583318));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(1046.5966, 1046.5966, (-1401.6411));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint((-7.800414592973399E-9), (-7.800414592973399E-9), (-0.33333333333333287));
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint((-1255.3828072), 1046.5966, 1046.5966);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test942()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(9.220590270857665E-9, 9.220590270857665E-9, 9.220590270857665E-9);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(6.0, 1.1102230246251565E-14, (-1625.720370188));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(6.0, (-1625.720370188), 0.1666666505023083);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.1666666505023083, 1339.431147082, 1339.431147082);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1339.431147082, 9.220590270857665E-9, (-242.848374));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray4 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray5 = gaussianFitter_ParameterGuesser3.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1852()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(6735.3448855, (-1.0), 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1.0), 6735.3448855, 6735.3448855);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(2514.5002114368126, 0.0, 2562.984107964123);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(5.0, (-77.292909499), (-1.0));
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(2514.5002114368126, 2562.984107964123, 2074.313172957);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint((-77.292909499), 2562.984107964123, (-972.9));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint((-1.0), 5.0, (-1.0));
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(2074.313172957, (-1.0), (-972.9));
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(2562.984107964123, (-136.0), 2074.313172957);
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test853()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 1028.0758837614312, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 1.0, 1028.0758837614312);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1.0, 0.0, 1028.0758837614312);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 2208.41763580461, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray5 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray6 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1.0, 0.0, 0.5);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-3510.7), 0.0, 1086.6);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-2283.1236776), 1.0, 1086.6);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-3510.7), (-2905.3340556003), 1.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1.0, 1.0, 1.0E-12);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser2.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser2.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser3 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser4 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      double[] doubleArray2 = new double[3];
      doubleArray2[0] = 1.0;
      doubleArray2[1] = 1086.6;
      doubleArray2[2] = 0.5;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2656()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1.0), (-1.0), 9.223372036854776E18);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, 9.223372036854776E18, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(6.283185307179586, (-1850.742477880037), 6.283185307179586);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(9.223372036854776E18, (-1.0), (-2273.09007));
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, 1018.7221751026972, (-1.0));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint((-1.0), 0.0, Double.NEGATIVE_INFINITY);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      weightedObservedPointArray0[6] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(9.223372036854776E18, (-1.0), 0.0);
      weightedObservedPointArray0[7] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, 2810.04015);
      weightedObservedPointArray0[8] = weightedObservedPoint7;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2531()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1.0), (-1.0), 9.223372036854776E18);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, 9.223372036854776E18, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(6.283185307179586, (-1850.742477880037), 6.283185307179586);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(9.223372036854776E18, (-1.0), (-2273.09007));
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, 1018.7221751026972, (-1.0));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint((-1.0), 0.0, Double.NEGATIVE_INFINITY);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint((-1.0), 4623.93, 9.223372036854776E18);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(9.223372036854776E18, (-1.0), 1018.7221751026972);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, 2810.04015);
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3078_dup1()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1.0), (-1.0), (-1992.73320345497));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1.0), 0.0, (-2136.671851294781));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-1.0), 0.0, (-2136.671851294781));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray4 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray5 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2115()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[3];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1.0), (-1529.9812), (-1992.73320345497));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1.0), 0.0, (-2136.671851294781));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-1.0), 0.0, (-2136.671851294781));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray5 = gaussianFitter_ParameterGuesser1.guess();
      double[] doubleArray6 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      gaussianFitter0.addObservedPoint(599.28434580177, 1899.2);
      gaussianFitter0.addObservedPoint(0.0, 0.0);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 2 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2716()  throws Throwable  {
    try {
      DifferentiableMultivariateVectorialOptimizer differentiableMultivariateVectorialOptimizer0 = null;
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint[] weightedObservedPointArray0 = gaussianFitter0.getObservations();
      double double0 = 0.0;
      gaussianFitter0.addObservedPoint(0.0, 0.0);
      gaussianFitter0.addObservedPoint(0.0, 0.0, 0.0);
      gaussianFitter0.addObservedPoint(0.0, 0.0);
      gaussianFitter0.addObservedPoint(3586.962790654, 3586.962790654);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2490()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint[] weightedObservedPointArray0 = gaussianFitter0.getObservations();
      gaussianFitter0.clearObservations();
      gaussianFitter0.addObservedPoint(0.0, 0.0);
      gaussianFitter0.addObservedPoint((-1.0), 0.0, 0.0);
      gaussianFitter0.addObservedPoint((-1.0), 0.0);
      gaussianFitter0.addObservedPoint(3586.962790654, 3586.962790654);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2026()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint[] weightedObservedPointArray0 = gaussianFitter0.getObservations();
      gaussianFitter0.clearObservations();
      gaussianFitter0.addObservedPoint(0.0, 0.0);
      gaussianFitter0.addObservedPoint(0.0, 0.0, 0.0);
      gaussianFitter0.addObservedPoint(0.0, 0.0);
      gaussianFitter0.addObservedPoint(3586.962790654, 3586.962790654);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3021()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1.0, 1.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 1.0, 1.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 1.0, 1.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1152.712196405), (-1152.712196405), 1.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      gaussianFitter0.addObservedPoint(1.625, 1.0, 1.0);
      gaussianFitter0.addObservedPoint(0.0, 1.0, 1.0);
      gaussianFitter0.addObservedPoint(1706.63757, (-1152.712196405));
      gaussianFitter0.addObservedPoint(0.0, 0.0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint[] weightedObservedPointArray0 = gaussianFitter0.getObservations();
      gaussianFitter0.addObservedPoint(0.0, 0.0);
      gaussianFitter0.addObservedPoint(0.0, 0.0, 0.0);
      gaussianFitter0.addObservedPoint(0.0, 0.0);
      gaussianFitter0.addObservedPoint(3586.962790654, 3586.962790654);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4044()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1353.3086253715956, (-3501.2840841632), (-1.0));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1353.3086253715956, 2394.44, 149.00867502163783);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-3501.2840841632), 0.0, 1327.3729);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1.0), 149.00867502163783, 1353.3086253715956);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, 1894.2976768778753, (-3501.2840841632));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(1894.2976768778753, (-2047.6683058346719), 1894.2976768778753);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(0.0, 0.0, 0.5);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(6.283185307179586, 0.0, (-3501.2840841632));
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4023()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1778.27450607171), (-1588.321102839703), (-1778.27450607171));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(985.1518240702893, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-1588.321102839703), (-1778.27450607171), 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1778.27450607171), 43.624483228037235, (-1778.27450607171));
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[6];
      weightedObservedPointArray1[0] = weightedObservedPoint2;
      weightedObservedPointArray1[1] = weightedObservedPoint2;
      weightedObservedPointArray1[2] = weightedObservedPoint1;
      weightedObservedPointArray1[3] = weightedObservedPoint0;
      weightedObservedPointArray1[4] = weightedObservedPoint3;
      weightedObservedPointArray1[5] = weightedObservedPoint2;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray1);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser2.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3446()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(378.8439, 378.8439, 378.8439);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 378.8439);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 378.8439, Double.NEGATIVE_INFINITY);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 378.8439, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(296.250343969, 378.8439, (-779.0));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint((-1104.3), (-779.0), (-779.0));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(378.8439, 1508.7, 0.0);
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint((-779.0), Double.NEGATIVE_INFINITY, (-266.1292));
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      gaussianFitter0.addObservedPoint(0.0, Double.NEGATIVE_INFINITY);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 1 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3635()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1353.3086253715956, (-3501.2840841632), (-1.0));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1353.3086253715956, 2394.44, 149.00867502163783);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-3501.2840841632), 0.0, 1327.3729);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-1.0), 149.00867502163783, 1353.3086253715956);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, 1894.2976768778753, (-3501.2840841632));
      weightedObservedPointArray0[5] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(1894.2976768778753, (-2047.6683058346719), 1894.2976768778753);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      weightedObservedPointArray0[7] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(6.283185307179586, 0.0, (-3501.2840841632));
      weightedObservedPointArray0[8] = weightedObservedPoint7;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3563()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[8];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 1289.95405649763, 2.2250738585072014E-306);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 1289.95405649763, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1289.95405649763, 2.2250738585072014E-306, 1.1102230246251565E-14);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(1.1102230246251565E-14, 1289.95405649763, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, 1.1102230246251565E-14);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(2366.23290205976, Double.NEGATIVE_INFINITY, (-1376.5223542842));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(2.2250738585072014E-306, 1289.95405649763, 1508.7);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(2.2250738585072014E-306, Double.NEGATIVE_INFINITY, 1.1102230246251565E-14);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3430()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(378.8439, 378.8439, 378.8439);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 378.8439, Double.NEGATIVE_INFINITY);
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 378.8439, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(296.250343969, 378.8439, (-779.0));
      weightedObservedPointArray0[4] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-1104.3), (-779.0), (-779.0));
      weightedObservedPointArray0[5] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(378.8439, 1508.7, 0.0);
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint((-779.0), Double.NEGATIVE_INFINITY, (-266.1292));
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      gaussianFitter0.addObservedPoint(0.0, Double.NEGATIVE_INFINITY);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 1 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2379()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1.0), (-1.0), 2551.408766);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1.0), 2551.408766, 2.147483647E9);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(2551.408766, 0.0, (-376.9146598));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, (-1.0), 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test132()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[8];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, 1289.95405649763, 2.2250738585072014E-306);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 1289.95405649763, (-146.0251873192559));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1289.95405649763, 1605.663, 1.1102230246251565E-14);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(1.1102230246251565E-14, 1289.95405649763, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, 1.1102230246251565E-14);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(2366.23290205976, Double.NEGATIVE_INFINITY, (-1376.5223542842));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(2.2250738585072014E-306, (-146.0251873192559), 1508.7);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(2.2250738585072014E-306, Double.NEGATIVE_INFINITY, 1.1102230246251565E-14);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3691()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[7];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, (-808.0), (-808.0));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, (-965.0));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, Double.POSITIVE_INFINITY, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-883.865), 0.0, 2383.020194704086);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(345.462061, 2859.4, (-262.87653));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, (-913.36533794876), (-984.5782707917643));
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3386()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2486.562967329781, 0.7249995199969751, 1.0E-12);
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.7249995199969751, 0.7249995199969751, 548.0);
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-321.793655181), (-321.793655181), 2486.562967329781);
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(402.341976742544, 2123.09139, 0.0);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      weightedObservedPointArray0[0] = weightedObservedPoint1;
      weightedObservedPointArray0[1] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(1380.5882076, 2.0, 2486.562967329781);
      weightedObservedPointArray0[2] = weightedObservedPoint4;
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      weightedObservedPointArray0[4] = weightedObservedPoint1;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      DifferentiableMultivariateVectorialOptimizer differentiableMultivariateVectorialOptimizer0 = null;
      GaussianFitter gaussianFitter1 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      GaussianFitter gaussianFitter2 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter2.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3444()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, Double.NEGATIVE_INFINITY, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, 0.0, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-11.422249931715347), 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3647()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, (-1083.166114), 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1.07374221298007E9, 0.0, 0.0);
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[7];
      weightedObservedPointArray1[0] = weightedObservedPoint0;
      weightedObservedPointArray1[1] = weightedObservedPoint0;
      weightedObservedPointArray1[2] = weightedObservedPoint0;
      weightedObservedPointArray1[3] = weightedObservedPoint1;
      weightedObservedPointArray1[4] = weightedObservedPoint1;
      weightedObservedPointArray1[5] = weightedObservedPoint0;
      weightedObservedPointArray1[6] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray1);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray1);
      double[] doubleArray3 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3643()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[7];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1003.6672), Double.POSITIVE_INFINITY, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(Double.POSITIVE_INFINITY, 0.0, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, 3343.6819812, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, (-1003.6672), 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(0.0, 4.53298771, (-1.0));
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3343()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[7];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1095.5128), 4293.661000202, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, (-1113.0), 2405.490220864609);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(0.0, 4293.661000202, (-1095.5128));
      weightedObservedPointArray0[2] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(2405.490220864609, (-1095.5128), 603.05901355226);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-815.43), 603.05901355226, (-1095.5128));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint((-1095.5128), (-815.43), 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(603.05901355226, 838.994, 603.05901355226);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      int int0 = 3148;
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2386()  throws Throwable  {
    try {
      DifferentiableMultivariateVectorialOptimizer differentiableMultivariateVectorialOptimizer0 = null;
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, (-1083.166114), 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1.07374221298007E9, 0.0, 2568.5272933);
      WeightedObservedPoint[] weightedObservedPointArray1 = new WeightedObservedPoint[7];
      weightedObservedPointArray1[0] = weightedObservedPoint0;
      weightedObservedPointArray1[1] = weightedObservedPoint0;
      weightedObservedPointArray1[2] = weightedObservedPoint0;
      weightedObservedPointArray1[3] = weightedObservedPoint1;
      weightedObservedPointArray1[4] = weightedObservedPoint1;
      weightedObservedPointArray1[5] = weightedObservedPoint0;
      weightedObservedPointArray1[6] = weightedObservedPoint0;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray1);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray1);
      double[] doubleArray4 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      DifferentiableMultivariateVectorialOptimizer differentiableMultivariateVectorialOptimizer1 = null;
      int int0 = 0;
      double[] doubleArray5 = gaussianFitter_ParameterGuesser0.guess();
      int int1 = (-1969);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2128()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1340.045862, (-1526.526287), (-1526.526287));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1526.526287), (-650.06241791), (-650.06241791));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1340.045862, 1647.084, 3308.26586);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(1101.232, 1585.0582799175, 1340.045862);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test186()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-1.0), 0.0, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-714.6889), 0.0, 2270.2762);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(2270.2762, 0.0, 2270.2762);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-2080.0020772969), 0.0, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray3 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray4 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray5 = gaussianFitter_ParameterGuesser1.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser2 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      int int0 = 0;
      int int1 = 3148;
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3541()  throws Throwable  {
    try {
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      gaussianFitter0.addObservedPoint(0.0, 0.0, 746.309858681464);
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(603.05901355226, 603.05901355226, 1584.5671936);
      gaussianFitter0.addObservedPoint(weightedObservedPoint0);
      gaussianFitter0.addObservedPoint(Double.NaN, 0.0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4282()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1.0, 1.0, 1.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1.0, 0.0, 1.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1.0, 0.0, 1.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 0.0, (-2058.121338479964));
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(2217.265724884, 1.0, 2217.265724884);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, 2855.7, 1.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(0.0, (-277.14248875704), 2855.7);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint((-1.0), (-1.0), (-277.14248875704));
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(1.0, (-277.14248875704), 2855.7);
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4028()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2.2250738585072014E-306, 2.2250738585072014E-306, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2.0, (-3781.2907), 2.2250738585072014E-306);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1044.4456279411781, 0.0, 2.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-3781.2907), (-1.0), 2.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(2.2250738585072014E-306, 0.0, 857.357099302137);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, (-3781.2907), (-3781.2907));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(0.0, 0.0, 2.0);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(2.2250738585072014E-306, 2.0, 2.0);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2465()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2.2250738585072014E-306, 2.2250738585072014E-306, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2.0, (-3781.2907), 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1044.4456279411781, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-3781.2907), (-1.0), 2.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(2.2250738585072014E-306, 0.0, 857.357099302137);
      weightedObservedPointArray0[4] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, (-3781.2907), 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(2.2250738585072014E-306, 2.0, 2.0);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3172()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(347.06031, 347.06031, (-1.0));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1612.9254776550642, 1612.9254776550642, 347.06031);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-1475.82790888581), 1612.9254776550642, 148.9677828927626);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(347.06031, 9.223372036854776E18, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-1475.82790888581), (-1.0), 1612.9254776550642);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, 0.0, 9.223372036854776E18);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3945()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-2055.0), -0.0, (-2055.0));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1836.808894826971, -0.0, (-1396.685207));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-812.5), (-3109.08037601), (-1396.685207));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(1836.808894826971, (-3137.8609196279), 1836.808894826971);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      Well19937c well19937c0 = new Well19937c();
      GaussianRandomGenerator gaussianRandomGenerator0 = new GaussianRandomGenerator(well19937c0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4152()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint((-2055.0), -0.0, (-2055.0));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1836.808894826971, -0.0, (-1391.5062556702758));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-812.5), (-3109.08037601), (-1391.5062556702758));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(1836.808894826971, (-3137.8609196279), 1836.808894826971);
      weightedObservedPointArray0[3] = weightedObservedPoint1;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      Well19937c well19937c0 = new Well19937c();
      GaussianRandomGenerator gaussianRandomGenerator0 = new GaussianRandomGenerator(well19937c0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test681()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2.2250738585072014E-306, 2.2250738585072014E-306, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(2.0, (-3781.2907), 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1044.4456279411781, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-3781.2907), (-1.0), 2.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(2.2250738585072014E-306, 0.0, 857.357099302137);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(0.0, (-3781.2907), 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(2.2250738585072014E-306, 2.0, 2.0);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(0.0, 0.0, 0.0);
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3665()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[6];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1.1102230246251565E-14, 1.1102230246251565E-14, 1.1102230246251565E-14);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(1.1102230246251565E-14, (-1.0), 1.1102230246251565E-14);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(768.0, 768.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(768.0, 768.0, (-1.0));
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-148.743), (-1230.8), (-929.0));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(1767.0, (-148.743), 1767.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2394()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(1.1102230246251565E-14, 1.1102230246251565E-14, 0.0);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1937.4558483), 0.0, 970.3200200269);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(1.1102230246251565E-14, 1.1102230246251565E-14, Double.POSITIVE_INFINITY);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(970.3200200269, 970.3200200269, (-2253.0274379));
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-2253.0274379), 907.712, 0.0);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(1.1102230246251565E-14, 1.0, 0.5);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint(1.0E-12, 1.1102230246251565E-14, 0.5);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(1.0, (-1937.4558483), 1.0);
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(0.0, 0.0, (-1906.284765326));
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test854()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[4];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(2929.8889505254847, 2929.8889505254847, 2929.8889505254847);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-2432.656662), (-1.1529355770535819), (-2432.656662));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-3046.301378388551), 0.0, (-2432.656662));
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(300.0, 300.0, 1385.22283584);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test694()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[9];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, Double.POSITIVE_INFINITY, 6.283185307179586);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint(3466.9024, Double.POSITIVE_INFINITY, 0.0);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(6.283185307179586, 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, 615.0218908669972, 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, (-2064.4435834571295), (-2437.0));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(1.0E-12, (-1.0), 0.0);
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint((-1.0), 0.0, 0.0);
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      WeightedObservedPoint weightedObservedPoint7 = new WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, (-3991.36078594096));
      weightedObservedPointArray0[7] = weightedObservedPoint7;
      WeightedObservedPoint weightedObservedPoint8 = new WeightedObservedPoint(615.0218908669972, 1257.3092185, 0.0);
      weightedObservedPointArray0[8] = weightedObservedPoint8;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      gaussianFitter0.fit(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2509()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, (-1895.769587), (-1895.769587));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-2839.2651), (-1895.769587), (-1895.769587));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-1.0), 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, (-2046.9371392803992), 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-2839.2651), 0.0, (-1.0));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      GaussianRandomGenerator gaussianRandomGenerator0 = new GaussianRandomGenerator((RandomGenerator) null);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2464()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[5];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(0.0, (-1895.769587), (-1895.769587));
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-1895.769587), (-1895.769587), (-1895.769587));
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint((-1.0), 0.0, 0.0);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint(0.0, (-2046.9371392803992), 0.0);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint(0.0, 0.0, (-1.0));
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      double[] doubleArray1 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser1 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray2 = gaussianFitter_ParameterGuesser1.guess();
      GaussianRandomGenerator gaussianRandomGenerator0 = new GaussianRandomGenerator((RandomGenerator) null);
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2480()  throws Throwable  {
    try {
      WeightedObservedPoint[] weightedObservedPointArray0 = new WeightedObservedPoint[7];
      WeightedObservedPoint weightedObservedPoint0 = new WeightedObservedPoint(915.172, 915.172, 1887.5362);
      weightedObservedPointArray0[0] = weightedObservedPoint0;
      WeightedObservedPoint weightedObservedPoint1 = new WeightedObservedPoint((-4801.31), (-4801.31), 791.70184874023);
      weightedObservedPointArray0[1] = weightedObservedPoint1;
      WeightedObservedPoint weightedObservedPoint2 = new WeightedObservedPoint(915.172, 915.172, 791.70184874023);
      weightedObservedPointArray0[2] = weightedObservedPoint2;
      WeightedObservedPoint weightedObservedPoint3 = new WeightedObservedPoint((-4801.31), 1887.5362, 1887.5362);
      weightedObservedPointArray0[3] = weightedObservedPoint3;
      WeightedObservedPoint weightedObservedPoint4 = new WeightedObservedPoint((-4801.31), 915.172, 915.172);
      weightedObservedPointArray0[4] = weightedObservedPoint4;
      WeightedObservedPoint weightedObservedPoint5 = new WeightedObservedPoint(915.172, (-360.2702970545), (-1382.0));
      weightedObservedPointArray0[5] = weightedObservedPoint5;
      WeightedObservedPoint weightedObservedPoint6 = new WeightedObservedPoint((-1382.0), 0.0, (-1382.0));
      weightedObservedPointArray0[6] = weightedObservedPoint6;
      GaussianFitter.ParameterGuesser gaussianFitter_ParameterGuesser0 = new GaussianFitter.ParameterGuesser(weightedObservedPointArray0);
      double[] doubleArray0 = gaussianFitter_ParameterGuesser0.guess();
      GaussianFitter gaussianFitter0 = new GaussianFitter((DifferentiableMultivariateVectorialOptimizer) null);
      // Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
      // 0 is smaller than the minimum (3)
      gaussianFitter0.fit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}