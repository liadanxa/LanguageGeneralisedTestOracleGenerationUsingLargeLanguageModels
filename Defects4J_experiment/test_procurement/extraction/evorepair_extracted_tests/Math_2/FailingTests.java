// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.util.stream.DoubleStream;
import java.util.stream.IntStream;
import java.util.stream.LongStream;
import org.apache.commons.math3.distribution.HypergeometricDistribution;
import org.apache.commons.math3.random.ISAACRandom;
import org.apache.commons.math3.random.JDKRandomGenerator;
import org.apache.commons.math3.random.MersenneTwister;
import org.apache.commons.math3.random.RandomAdaptor;
import org.apache.commons.math3.random.RandomGenerator;
import org.apache.commons.math3.random.SynchronizedRandomGenerator;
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

public class FailingTests {

public void test822()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(5020, 2, 2);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2);
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(204);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      int int1 = hypergeometricDistribution0.sample();
      double double3 = hypergeometricDistribution0.cumulativeProbability(2);
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double4 = hypergeometricDistribution0.getNumericalVariance();
      double double5 = hypergeometricDistribution0.cumulativeProbability(0);
      hypergeometricDistribution0.reseedRandomGenerator((-2836L));
      double double6 = hypergeometricDistribution0.cumulativeProbability(0);
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      hypergeometricDistribution0.reseedRandomGenerator(1L);
      double double7 = hypergeometricDistribution0.getNumericalMean();
      double double8 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(204);
      int int3 = hypergeometricDistribution0.getPopulationSize();
      double double9 = hypergeometricDistribution0.getNumericalMean();
      double double10 = hypergeometricDistribution0.getNumericalVariance();
      double double11 = hypergeometricDistribution0.getNumericalVariance();
      double double12 = hypergeometricDistribution0.probability(0);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (-1,808) must be less than or equal to upper endpoint (-3,946)
      hypergeometricDistribution0.cumulativeProbability((-1808), (-3946));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(5020, 0, 0);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(204);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      int int1 = hypergeometricDistribution0.sample();
      double double2 = hypergeometricDistribution0.cumulativeProbability(0);
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      double double4 = hypergeometricDistribution0.cumulativeProbability(0);
      hypergeometricDistribution0.reseedRandomGenerator((-2836L));
      double double5 = hypergeometricDistribution0.cumulativeProbability(0);
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      hypergeometricDistribution0.reseedRandomGenerator(1L);
      double double6 = hypergeometricDistribution0.getNumericalMean();
      double double7 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(204);
      int int3 = hypergeometricDistribution0.getPopulationSize();
      double double8 = hypergeometricDistribution0.getNumericalMean();
      double double9 = hypergeometricDistribution0.getNumericalVariance();
      double double10 = hypergeometricDistribution0.getNumericalVariance();
      double double11 = hypergeometricDistribution0.probability(0);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (-1,808) must be less than or equal to upper endpoint (-3,946)
      hypergeometricDistribution0.cumulativeProbability((-1808), (-3946));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2942()  throws Throwable  {
    try {
      int int0 = 126;
      Random.setNextRandom(126);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(126, 124, 1);
      int int1 = hypergeometricDistribution0.sample();
      int[] intArray0 = hypergeometricDistribution0.sample(124);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(124);
      int int2 = 2;
      double double1 = hypergeometricDistribution0.probability(2);
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int int4 = hypergeometricDistribution0.sample();
      double double2 = hypergeometricDistribution0.probability(935);
      hypergeometricDistribution0.reseedRandomGenerator(0L);
      int[] intArray1 = hypergeometricDistribution0.sample(1);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1) must be less than or equal to upper endpoint (-2,788)
      hypergeometricDistribution0.cumulativeProbability(1, (-2788));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test919()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a(1543);
      int int0 = 2;
      double double0 = well512a0.nextGaussian();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well512a0, 1543, 2, 2);
      double double1 = hypergeometricDistribution0.probability(1543);
      well512a0.setSeed((long) 2);
      double double2 = well512a0.nextGaussian();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double5 = hypergeometricDistribution0.probability(1543);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      hypergeometricDistribution0.reseedRandomGenerator((-2408));
      int int3 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int4 = hypergeometricDistribution0.getSampleSize();
      int[] intArray0 = hypergeometricDistribution0.sample(2);
      int[] intArray1 = hypergeometricDistribution0.sample(631);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(2, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(999, 0, 0);
      int int0 = hypergeometricDistribution0.sample();
      int int1 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator((-1425L));
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      int int5 = hypergeometricDistribution0.getNumberOfSuccesses();
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (999) must be less than or equal to upper endpoint (1)
      hypergeometricDistribution0.cumulativeProbability(999, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2043()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(369, 369, 369);
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(0.7992938814502354);
      hypergeometricDistribution0.reseedRandomGenerator(369);
      int int1 = hypergeometricDistribution0.sample();
      int[] intArray0 = new int[6];
      intArray0[0] = 369;
      intArray0[1] = 369;
      intArray0[3] = 49;
      intArray0[3] = 369;
      intArray0[4] = 369;
      intArray0[5] = 369;
      Well1024a well1024a0 = new Well1024a(intArray0);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well1024a0, 2015, 369, 2015);
      int int2 = hypergeometricDistribution1.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,128) must be less than or equal to upper endpoint (369)
      hypergeometricDistribution1.cumulativeProbability(2128, 369);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1272()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(369, 369, 369);
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(0.7992938814502354);
      hypergeometricDistribution0.reseedRandomGenerator(369);
      int int1 = hypergeometricDistribution0.sample();
      int[] intArray0 = new int[6];
      intArray0[0] = 369;
      intArray0[1] = 369;
      intArray0[3] = 49;
      intArray0[3] = 369;
      intArray0[4] = 369;
      intArray0[5] = 369;
      Well1024a well1024a0 = new Well1024a(369);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well1024a0, 1997, 369, 1997);
      int int2 = hypergeometricDistribution1.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,128) must be less than or equal to upper endpoint (369)
      hypergeometricDistribution1.cumulativeProbability(2128, 369);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(895, 895, 0);
      int int0 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-93)
      hypergeometricDistribution0.cumulativeProbability(0, (-93));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2512()  throws Throwable  {
    try {
      int int0 = 355;
      int int1 = 1;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(355, 1, 1);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int[] intArray0 = hypergeometricDistribution0.sample(1224);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.cumulativeProbability(355);
      double double2 = hypergeometricDistribution0.probability(0);
      double double3 = (-1750.57998);
      int int3 = 34;
      int int4 = 44497;
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (44,497) must be less than or equal to upper endpoint (1,224)
      hypergeometricDistribution0.cumulativeProbability(44497, 1224);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1650()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1395, 1395, 1395);
      double double0 = hypergeometricDistribution0.probability(725);
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      hypergeometricDistribution0.reseedRandomGenerator(725);
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int2 = hypergeometricDistribution0.getPopulationSize();
      double double1 = hypergeometricDistribution0.upperCumulativeProbability((-1870));
      hypergeometricDistribution0.reseedRandomGenerator((-1985L));
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability((-1779));
      double double3 = hypergeometricDistribution0.cumulativeProbability(725);
      int int4 = hypergeometricDistribution0.sample();
      double double4 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(0L);
      int int5 = hypergeometricDistribution0.getPopulationSize();
      int int6 = hypergeometricDistribution0.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (655) must be less than or equal to upper endpoint (-4,650)
      hypergeometricDistribution0.cumulativeProbability(655, (-4650));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1940()  throws Throwable  {
    try {
      int int0 = 2;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2, 2, 2);
      double double0 = hypergeometricDistribution0.cumulativeProbability(2);
      double double1 = hypergeometricDistribution0.cumulativeProbability(2);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.sample();
      double double2 = hypergeometricDistribution0.cumulativeProbability(2);
      int int3 = hypergeometricDistribution0.sample();
      int int4 = hypergeometricDistribution0.getSampleSize();
      Well44497a well44497a0 = new Well44497a(2);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well44497a0, 1499, 2, 466);
      int[] intArray0 = hypergeometricDistribution1.sample(2);
      HypergeometricDistribution hypergeometricDistribution2 = new HypergeometricDistribution(well44497a0, 2, 2, 2);
      double double3 = hypergeometricDistribution2.upperCumulativeProbability(2);
      int int5 = hypergeometricDistribution1.getSupportUpperBound();
      int int6 = hypergeometricDistribution2.sample();
      double double4 = hypergeometricDistribution0.calculateNumericalVariance();
      int int7 = hypergeometricDistribution1.getPopulationSize();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2) must be less than or equal to upper endpoint (-325)
      hypergeometricDistribution0.cumulativeProbability(2, (-325));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5690()  throws Throwable  {
    try {
      int int0 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1780, 0, 154);
      int[] intArray0 = hypergeometricDistribution0.sample(1780);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.cumulativeProbability(0);
      double double2 = hypergeometricDistribution0.probability((-647));
      int int1 = 969;
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(1111);
      Well1024a well1024a0 = new Well1024a(intArray0);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well1024a0, 2177, 2177, 1780);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (969) must be less than or equal to upper endpoint (154)
      hypergeometricDistribution0.cumulativeProbability(969, 154);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5153()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1780, 0, 154);
      int[] intArray0 = hypergeometricDistribution0.sample(1780);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.cumulativeProbability(0);
      double double2 = hypergeometricDistribution0.probability((-647));
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(1111);
      Well1024a well1024a0 = new Well1024a(intArray0);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well1024a0, 2177, 2177, 1780);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (969) must be less than or equal to upper endpoint (154)
      hypergeometricDistribution0.cumulativeProbability(969, 154);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26()  throws Throwable  {
    try {
      JDKRandomGenerator jDKRandomGenerator0 = new JDKRandomGenerator();
      IntStream intStream0 = jDKRandomGenerator0.ints(0L);
      float float0 = jDKRandomGenerator0.nextFloat();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(jDKRandomGenerator0, 2, 2, 2);
      int int0 = hypergeometricDistribution0.sample();
      int int1 = hypergeometricDistribution0.getPopulationSize();
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-2,264)
      hypergeometricDistribution0.cumulativeProbability(0, (-2264));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test98()  throws Throwable  {
    try {
      int int0 = 1087;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(3499, 1087, 3499);
      hypergeometricDistribution0.reseedRandomGenerator(0L);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.sample();
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.calculateNumericalVariance();
      int int5 = hypergeometricDistribution0.solveInverseCumulativeProbability(0L, 907, 1087);
      int int6 = hypergeometricDistribution0.getSampleSize();
      double double2 = hypergeometricDistribution0.cumulativeProbability(0, 1087);
      int int7 = hypergeometricDistribution0.getSupportLowerBound();
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(1087);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (617) must be less than or equal to upper endpoint (-3,171)
      hypergeometricDistribution0.cumulativeProbability(617, (-3171));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test457()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1247, 63, 63);
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      hypergeometricDistribution0.reseedRandomGenerator(4294967295L);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.cumulativeProbability(63);
      double double2 = hypergeometricDistribution0.probability(1247);
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.cumulativeProbability(0, 0);
      double double4 = hypergeometricDistribution0.probability((-5258));
      int int5 = hypergeometricDistribution0.getSampleSize();
      int int6 = hypergeometricDistribution0.sample();
      int int7 = hypergeometricDistribution0.getSampleSize();
      int int8 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int9 = hypergeometricDistribution0.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-3,759)
      hypergeometricDistribution0.cumulativeProbability(0, (-3759));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1248()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1247, 63, 63);
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double0 = hypergeometricDistribution0.probability(63);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      double double2 = hypergeometricDistribution0.probability(1247);
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.cumulativeProbability(0, 0);
      double double4 = hypergeometricDistribution0.probability((-5258));
      double double5 = hypergeometricDistribution0.upperCumulativeProbability((-720));
      int int5 = hypergeometricDistribution0.getSampleSize();
      int int6 = hypergeometricDistribution0.sample();
      int int7 = hypergeometricDistribution0.getSampleSize();
      int int8 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int9 = hypergeometricDistribution0.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-3,759)
      hypergeometricDistribution0.cumulativeProbability(0, (-3759));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28_dup1()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1247, 63, 63);
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double0 = hypergeometricDistribution0.probability(63);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      hypergeometricDistribution0.reseedRandomGenerator(4294967295L);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      double double2 = hypergeometricDistribution0.cumulativeProbability(63);
      double double3 = hypergeometricDistribution0.probability(1247);
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      double double4 = hypergeometricDistribution0.cumulativeProbability(0, 0);
      double double5 = hypergeometricDistribution0.probability((-5258));
      double double6 = hypergeometricDistribution0.upperCumulativeProbability((-720));
      int int5 = hypergeometricDistribution0.getSampleSize();
      int int6 = hypergeometricDistribution0.sample();
      int int7 = hypergeometricDistribution0.getSampleSize();
      int int8 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int9 = hypergeometricDistribution0.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-3,759)
      hypergeometricDistribution0.cumulativeProbability(0, (-3759));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test98_dup1()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(624, 0, 516);
      int int0 = hypergeometricDistribution0.sample();
      int int1 = hypergeometricDistribution0.getPopulationSize();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int[] intArray0 = hypergeometricDistribution0.sample(2);
      int int4 = hypergeometricDistribution0.sample();
      int int5 = hypergeometricDistribution0.getSupportUpperBound();
      double double0 = hypergeometricDistribution0.cumulativeProbability(4267);
      int int6 = hypergeometricDistribution0.solveInverseCumulativeProbability((-1.4015110811648513E195), 1373, 0);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (624) must be less than or equal to upper endpoint (-72)
      hypergeometricDistribution0.cumulativeProbability(624, (-72));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72_dup1()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(217, 2, 0);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int[] intArray0 = hypergeometricDistribution0.sample(1107);
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(2);
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      double double2 = hypergeometricDistribution0.cumulativeProbability(2424);
      int int1 = hypergeometricDistribution0.getSampleSize();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      double double4 = hypergeometricDistribution0.probability(2);
      double double5 = hypergeometricDistribution0.cumulativeProbability(0);
      int int2 = hypergeometricDistribution0.getSampleSize();
      int int3 = hypergeometricDistribution0.getPopulationSize();
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      int int5 = 0;
      hypergeometricDistribution0.reseedRandomGenerator((-1606L));
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (217) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(217, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40()  throws Throwable  {
    try {
      int int0 = 4183;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(4183, 4183, 4183);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.probability(4183);
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(4183);
      double double3 = hypergeometricDistribution0.cumulativeProbability((-1203));
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,741) must be less than or equal to upper endpoint (-1,203)
      hypergeometricDistribution0.cumulativeProbability(1741, (-1203));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test96()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1628, 0, 1628);
      int int0 = hypergeometricDistribution0.sample();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSampleSize();
      double double0 = hypergeometricDistribution0.probability(0);
      int int3 = hypergeometricDistribution0.sample();
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1943), (-1943));
      int int4 = hypergeometricDistribution0.solveInverseCumulativeProbability((-2891.9699375), 0, 1628);
      double double2 = hypergeometricDistribution0.probability(0);
      int int5 = hypergeometricDistribution0.getSampleSize();
      hypergeometricDistribution0.reseedRandomGenerator(1628);
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(1628);
      double double4 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,419) must be less than or equal to upper endpoint (605)
      hypergeometricDistribution0.cumulativeProbability(1419, 605);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      int int0 = 1;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1, 1, 0);
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(6170.6616688, 0, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-1,615)
      hypergeometricDistribution0.cumulativeProbability(0, (-1615));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1929()  throws Throwable  {
    try {
      int[] intArray0 = new int[9];
      intArray0[0] = 2839;
      intArray0[1] = 2839;
      intArray0[2] = 2839;
      intArray0[3] = 2839;
      intArray0[4] = 638;
      intArray0[5] = 638;
      intArray0[6] = 638;
      intArray0[7] = 2839;
      intArray0[8] = 638;
      Well44497b well44497b0 = new Well44497b(intArray0);
      float float0 = well44497b0.nextFloat();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2839, 1, 638);
      int int0 = hypergeometricDistribution0.sample();
      int int1 = hypergeometricDistribution0.getPopulationSize();
      well44497b0.setSeed((long) 2839);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,839) must be less than or equal to upper endpoint (330)
      hypergeometricDistribution0.cumulativeProbability(2839, 330);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72_dup2()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 12, 12, 12);
      int int0 = 0;
      double double0 = hypergeometricDistribution0.cumulativeProbability(0, 0);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (-1) must be less than or equal to upper endpoint (-891)
      hypergeometricDistribution0.cumulativeProbability((-1), (-891));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test64()  throws Throwable  {
    try {
      int int0 = 1;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2847, 1, 1);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      int int3 = hypergeometricDistribution0.getNumberOfSuccesses();
      hypergeometricDistribution0.reseedRandomGenerator(2847);
      double double1 = hypergeometricDistribution0.probability(2847);
      hypergeometricDistribution0.reseedRandomGenerator(0L);
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      double double2 = hypergeometricDistribution0.calculateNumericalVariance();
      int int5 = hypergeometricDistribution0.sample();
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double4 = hypergeometricDistribution0.getNumericalMean();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,357) must be less than or equal to upper endpoint (-1,373)
      hypergeometricDistribution0.cumulativeProbability(1357, (-1373));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34_dup1()  throws Throwable  {
    try {
      int int0 = 1933;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1933, 0, 0);
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1933, 1933);
      hypergeometricDistribution0.reseedRandomGenerator(302);
      int[] intArray0 = hypergeometricDistribution0.sample(302);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,933) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1933, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22()  throws Throwable  {
    try {
      Well19937a well19937a0 = new Well19937a();
      int int0 = 2919;
      int int1 = well19937a0.nextInt();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well19937a0, 2919, 0, 2919);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      long long0 = well19937a0.nextLong(4294967295L);
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(0, (-665010286), (-376));
      int int4 = hypergeometricDistribution0.getPopulationSize();
      double double0 = hypergeometricDistribution0.probability(0);
      well19937a0.clear();
      int int5 = (-2508);
      int int6 = hypergeometricDistribution0.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,919) must be less than or equal to upper endpoint (139)
      hypergeometricDistribution0.cumulativeProbability(2919, 139);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test398()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 12, 12, 12);
      int int0 = 0;
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability(0);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.cumulativeProbability(490);
      double double3 = hypergeometricDistribution0.getNumericalMean();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (12) must be less than or equal to upper endpoint (2)
      hypergeometricDistribution0.cumulativeProbability(12, 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3557()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1015, 909, 412);
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      hypergeometricDistribution0.reseedRandomGenerator(1015);
      double double0 = hypergeometricDistribution0.calculateNumericalVariance();
      int int1 = hypergeometricDistribution0.sample();
      double double1 = hypergeometricDistribution0.getNumericalMean();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (-873) must be less than or equal to upper endpoint (-4,669)
      hypergeometricDistribution0.cumulativeProbability((-873), (-4669));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test66()  throws Throwable  {
    try {
      int int0 = 656;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(656, 656, 656);
      int int1 = hypergeometricDistribution0.sample();
      int int2 = 689;
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (689) must be less than or equal to upper endpoint (656)
      hypergeometricDistribution0.cumulativeProbability(689, 656);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36_dup1()  throws Throwable  {
    try {
      int int0 = 2;
      Well1024a well1024a0 = new Well1024a(2);
      int int1 = 0;
      double double0 = well1024a0.nextGaussian();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well1024a0, 2, 0, 2);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2) must be less than or equal to upper endpoint (1)
      hypergeometricDistribution0.cumulativeProbability(2, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
    try {
      int int0 = 3512;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(3512, 3512, 3512);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = 310;
      double double0 = hypergeometricDistribution0.cumulativeProbability(310);
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(3512);
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      int int5 = (-696);
      double double2 = hypergeometricDistribution0.cumulativeProbability(0, 2812);
      int int6 = hypergeometricDistribution0.solveInverseCumulativeProbability((-4924.4734403), 2, 310);
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-1)
      hypergeometricDistribution0.cumulativeProbability(0, (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10_dup1()  throws Throwable  {
    try {
      long long0 = (-1L);
      ISAACRandom iSAACRandom0 = new ISAACRandom((-1L));
      int int0 = 2789;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(iSAACRandom0, 2789, 981, 981);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      iSAACRandom0.setSeed((long) 0);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,789) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(2789, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12551()  throws Throwable  {
    try {
      int int0 = 335;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(335, 335, 335);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(0);
      hypergeometricDistribution0.reseedRandomGenerator(2050L);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.getNumericalMean();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (335) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(335, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12550()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(335, 335, 335);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(0);
      hypergeometricDistribution0.reseedRandomGenerator(2050L);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.getNumericalMean();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (335) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(335, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12418()  throws Throwable  {
    try {
      int int0 = 335;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(335, 335, 335);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = 0;
      double double1 = hypergeometricDistribution0.upperCumulativeProbability((-137));
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(0);
      hypergeometricDistribution0.reseedRandomGenerator(2050L);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.getNumericalMean();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (335) must be less than or equal to upper endpoint (17)
      hypergeometricDistribution0.cumulativeProbability(335, 17);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8122()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(335, 335, 335);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(0);
      hypergeometricDistribution0.reseedRandomGenerator(2050L);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.getNumericalMean();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = 0;
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (335) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(335, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4()  throws Throwable  {
    try {
      int int0 = 0;
      int int1 = 1108;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1304, 0, 1108);
      double double0 = hypergeometricDistribution0.probability(0);
      double double1 = hypergeometricDistribution0.probability(0);
      int int2 = hypergeometricDistribution0.sample();
      int int3 = hypergeometricDistribution0.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,108) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1108, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test263()  throws Throwable  {
    try {
      Well19937a well19937a0 = new Well19937a();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well19937a0, 346, 346, 18);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.calculateNumericalVariance();
      double double2 = hypergeometricDistribution0.getNumericalMean();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (346) must be less than or equal to upper endpoint (-475)
      hypergeometricDistribution0.cumulativeProbability(346, (-475));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20_dup1()  throws Throwable  {
    try {
      Well19937a well19937a0 = new Well19937a();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well19937a0, 346, 346, 0);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.calculateNumericalVariance();
      double double2 = hypergeometricDistribution0.getNumericalMean();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (346) must be less than or equal to upper endpoint (-475)
      hypergeometricDistribution0.cumulativeProbability(346, (-475));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3410()  throws Throwable  {
    try {
      int int0 = 193;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(193, 193, 193);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1047);
      double double1 = hypergeometricDistribution0.getNumericalMean();
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (193) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(193, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3352()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(193, 193, 193);
      int int0 = 1047;
      double double0 = hypergeometricDistribution0.cumulativeProbability(1047);
      double double1 = hypergeometricDistribution0.getNumericalMean();
      double double2 = hypergeometricDistribution0.cumulativeProbability(1047);
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(193);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (193) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(193, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2792()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(193, 193, 193);
      int int0 = 1047;
      double double0 = hypergeometricDistribution0.cumulativeProbability(1047);
      double double1 = hypergeometricDistribution0.getNumericalMean();
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(193);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (193) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(193, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30_dup1()  throws Throwable  {
    try {
      int int0 = 193;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(193, 193, 193);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1085);
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(193);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (193) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(193, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test96_dup1()  throws Throwable  {
    try {
      int int0 = 191;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(191, 191, 191);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.cumulativeProbability(191);
      double double2 = hypergeometricDistribution0.probability(1273);
      double double3 = hypergeometricDistribution0.getNumericalMean();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (191) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(191, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test300()  throws Throwable  {
    try {
      int int0 = 2004;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2004, 2004, 2004);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = (-1425);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,004) must be less than or equal to upper endpoint (-1,425)
      hypergeometricDistribution0.cumulativeProbability(2004, (-1425));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test452()  throws Throwable  {
    try {
      int int0 = 696;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(696, 260, 696);
      int int1 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.cumulativeProbability((-681));
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(696);
      double double3 = hypergeometricDistribution0.getNumericalMean();
      double double4 = hypergeometricDistribution0.calculateNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (260) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(260, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1268()  throws Throwable  {
    try {
      int int0 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(262, 1, 0);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.sample();
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (512) must be less than or equal to upper endpoint (-1,714)
      hypergeometricDistribution0.cumulativeProbability(512, (-1714));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10_dup2()  throws Throwable  {
    try {
      int int0 = 538;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(538, 538, 0);
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(0, 0, 0);
      int int2 = 0;
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      hypergeometricDistribution0.reseedRandomGenerator(0);
      int int4 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 0, 0);
      int int5 = (-1233);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability((-1233));
      double double1 = hypergeometricDistribution0.cumulativeProbability(0, 0);
      double double2 = hypergeometricDistribution0.cumulativeProbability(0);
      int int6 = hypergeometricDistribution0.getSampleSize();
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      int int7 = hypergeometricDistribution0.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.probability(0);
      int int8 = hypergeometricDistribution0.sample();
      int int9 = hypergeometricDistribution0.getSampleSize();
      double double4 = hypergeometricDistribution0.cumulativeProbability(0);
      int int10 = (-156);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-156)
      hypergeometricDistribution0.cumulativeProbability(0, (-156));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18_dup1()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(212, 212, 212);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double0 = hypergeometricDistribution0.cumulativeProbability(212);
      double double1 = hypergeometricDistribution0.probability(0);
      double double2 = hypergeometricDistribution0.probability(212);
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = hypergeometricDistribution0.getPopulationSize();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      int int4 = hypergeometricDistribution0.getPopulationSize();
      int int5 = hypergeometricDistribution0.getSampleSize();
      int int6 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double4 = hypergeometricDistribution0.cumulativeProbability(0, 212);
      double double5 = hypergeometricDistribution0.cumulativeProbability(212);
      double double6 = hypergeometricDistribution0.cumulativeProbability(212);
      int int7 = hypergeometricDistribution0.getSampleSize();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (212) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(212, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76()  throws Throwable  {
    try {
      int[] intArray0 = new int[0];
      Well1024a well1024a0 = new Well1024a(intArray0);
      int int0 = 401;
      int int1 = well1024a0.nextInt();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well1024a0, 833, 833, 401);
      double double0 = hypergeometricDistribution0.cumulativeProbability(669);
      int int2 = hypergeometricDistribution0.sample();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      well1024a0.setSeed(1354774926);
      int int3 = hypergeometricDistribution0.sample();
      double double2 = hypergeometricDistribution0.getNumericalMean();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      int int4 = hypergeometricDistribution0.getPopulationSize();
      double double4 = hypergeometricDistribution0.cumulativeProbability(1433, 1433);
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      double double5 = hypergeometricDistribution0.probability(0);
      int int6 = hypergeometricDistribution0.getSupportUpperBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (833) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(833, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1097()  throws Throwable  {
    try {
      int int0 = 1373;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1042, 804, 1013);
      hypergeometricDistribution0.reseedRandomGenerator(1423L);
      int int1 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.probability(1373);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(1413);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,902) must be less than or equal to upper endpoint (-3,377)
      hypergeometricDistribution0.cumulativeProbability(2902, (-3377));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(848, 848, 848);
      int int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(848, 848, 848);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      double double1 = hypergeometricDistribution0.calculateNumericalVariance();
      int int1 = 0;
      double double2 = hypergeometricDistribution0.probability(0);
      double double3 = hypergeometricDistribution0.probability(0);
      int int2 = hypergeometricDistribution0.getSampleSize();
      double double4 = hypergeometricDistribution0.probability(848);
      double double5 = hypergeometricDistribution0.getNumericalVariance();
      double double6 = hypergeometricDistribution0.cumulativeProbability(848);
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      int int4 = hypergeometricDistribution0.sample();
      double double7 = hypergeometricDistribution0.cumulativeProbability(848);
      int[] intArray0 = hypergeometricDistribution0.sample(848);
      int int5 = hypergeometricDistribution0.getSupportUpperBound();
      int int6 = hypergeometricDistribution0.getSupportUpperBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,268) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1268, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18_dup2()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a();
      int int0 = 2;
      int int1 = well512a0.nextInt(2);
      double double0 = well512a0.nextGaussian();
      boolean boolean0 = well512a0.nextBoolean();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well512a0, 839, 839, 839);
      hypergeometricDistribution0.reseedRandomGenerator(839);
      int[] intArray0 = hypergeometricDistribution0.sample(1);
      boolean boolean1 = hypergeometricDistribution0.isSupportConnected();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      boolean boolean2 = hypergeometricDistribution0.isSupportConnected();
      int int5 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(1352);
      hypergeometricDistribution0.reseedRandomGenerator(839);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,352) must be less than or equal to upper endpoint (-1,824)
      hypergeometricDistribution0.cumulativeProbability(1352, (-1824));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1065()  throws Throwable  {
    try {
      int int0 = 1562;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1562, 2, 2);
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int2 = hypergeometricDistribution0.getPopulationSize();
      int int3 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2);
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      int int5 = hypergeometricDistribution0.getSupportUpperBound();
      int int6 = hypergeometricDistribution0.getSupportUpperBound();
      int int7 = (-1);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2) must be less than or equal to upper endpoint (-1)
      hypergeometricDistribution0.cumulativeProbability(2, (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1272_dup1()  throws Throwable  {
    try {
      ISAACRandom iSAACRandom0 = new ISAACRandom(1657);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(iSAACRandom0, 1657, 405, 164);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability((-795));
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.sample();
      int int2 = hypergeometricDistribution0.getPopulationSize();
      MersenneTwister mersenneTwister0 = new MersenneTwister(405);
      mersenneTwister0.clear();
      byte[] byteArray0 = new byte[0];
      mersenneTwister0.nextBytes(byteArray0);
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      int int4 = hypergeometricDistribution0.getSampleSize();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (401) must be less than or equal to upper endpoint (-848)
      hypergeometricDistribution0.cumulativeProbability(401, (-848));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test46()  throws Throwable  {
    try {
      MersenneTwister mersenneTwister0 = new MersenneTwister();
      int int0 = 1657;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(mersenneTwister0, 1657, 1657, 0);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(1657);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = hypergeometricDistribution0.sample();
      int int3 = hypergeometricDistribution0.getPopulationSize();
      mersenneTwister0.clear();
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      int int5 = hypergeometricDistribution0.getSampleSize();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,657) must be less than or equal to upper endpoint (105)
      hypergeometricDistribution0.cumulativeProbability(1657, 105);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test55()  throws Throwable  {
    try {
      int int0 = 1240;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1240, 1240, 1240);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double0 = hypergeometricDistribution0.cumulativeProbability((-949), 1240);
      long long0 = 0L;
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,501) must be less than or equal to upper endpoint (1,240)
      hypergeometricDistribution0.cumulativeProbability(1501, 1240);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test500()  throws Throwable  {
    try {
      int int0 = 1187;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1187, 1187, 1187);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1187, 1187);
      hypergeometricDistribution0.reseedRandomGenerator(1187);
      long long0 = 1416L;
      double double1 = 544.0;
      int int1 = hypergeometricDistribution0.sample();
      int int2 = 0;
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,621) must be less than or equal to upper endpoint (1,187)
      hypergeometricDistribution0.cumulativeProbability(1621, 1187);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test87()  throws Throwable  {
    try {
      int int0 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 1, 0, 0);
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(1, 1, 1);
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (365) must be less than or equal to upper endpoint (1)
      hypergeometricDistribution0.cumulativeProbability(365, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1, 0, 0);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      double double0 = hypergeometricDistribution0.probability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-2542), 0);
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 1, 1);
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(0);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(0);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-2,542)
      hypergeometricDistribution0.cumulativeProbability(0, (-2542));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59()  throws Throwable  {
    try {
      int int0 = 1779;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 1779, 1779, 1779);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getPopulationSize();
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 1779, 0);
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,779) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1779, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1, 0, 0);
      double double0 = hypergeometricDistribution0.probability(0);
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(0);
      int int1 = hypergeometricDistribution0.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (-265) must be less than or equal to upper endpoint (-849)
      hypergeometricDistribution0.cumulativeProbability((-265), (-849));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44()  throws Throwable  {
    try {
      int int0 = 266;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(266, 266, 266);
      double double0 = hypergeometricDistribution0.cumulativeProbability(266);
      int int1 = 91;
      int[] intArray0 = hypergeometricDistribution0.sample(91);
      int int2 = (-879);
      double double1 = 0.0;
      int int3 = (-2147);
      double double2 = hypergeometricDistribution0.probability(1485);
      int int4 = (-2313);
      int int5 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 91, 0);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability((-2147));
      double double4 = hypergeometricDistribution0.probability(266);
      int int6 = hypergeometricDistribution0.solveInverseCumulativeProbability(266, 0, 0);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-2,313)
      hypergeometricDistribution0.cumulativeProbability(0, (-2313));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59_dup1()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1260, 0, 1260);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(1);
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0);
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double3 = hypergeometricDistribution0.cumulativeProbability(0, 0);
      hypergeometricDistribution0.reseedRandomGenerator(2819561105158720014L);
      hypergeometricDistribution0.reseedRandomGenerator(0);
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(1260, 0, 0);
      double double4 = hypergeometricDistribution0.cumulativeProbability(0);
      int int2 = hypergeometricDistribution0.getSampleSize();
      int int3 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int4 = hypergeometricDistribution0.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,260) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1260, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23()  throws Throwable  {
    try {
      int int0 = 2623;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2623, 2623, 2623);
      double double0 = hypergeometricDistribution0.probability(2623);
      double double1 = hypergeometricDistribution0.probability((-76));
      int int1 = (-2865);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,623) must be less than or equal to upper endpoint (-2,865)
      hypergeometricDistribution0.cumulativeProbability(2623, (-2865));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test858()  throws Throwable  {
    try {
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 99;
      intArray0[2] = 0;
      intArray0[3] = 552;
      ISAACRandom iSAACRandom0 = new ISAACRandom(0L);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(iSAACRandom0, 1289, 99, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(99);
      int int0 = hypergeometricDistribution0.sample();
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1846));
      double double2 = hypergeometricDistribution0.calculateNumericalVariance();
      int[] intArray1 = new int[3];
      intArray1[0] = 99;
      intArray1[1] = 0;
      intArray1[2] = 3755;
      Well44497b well44497b0 = new Well44497b(intArray1);
      double double3 = well44497b0.nextDouble();
      double double4 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,638) must be less than or equal to upper endpoint (1,883)
      hypergeometricDistribution0.cumulativeProbability(2638, 1883);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test55_dup1()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a();
      float float0 = well44497a0.nextFloat();
      int int0 = 1515;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 1515, 1515, 0);
      double double0 = hypergeometricDistribution0.calculateNumericalVariance();
      int int1 = 0;
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.cumulativeProbability(0, 0);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,069) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1069, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1076()  throws Throwable  {
    try {
      Well1024a well1024a0 = new Well1024a(48);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(48, 48, 0);
      double double0 = well1024a0.nextGaussian();
      int int0 = hypergeometricDistribution0.sample();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      float float0 = well1024a0.nextFloat();
      int int1 = 1159;
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(1159);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,159) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1159, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1235()  throws Throwable  {
    try {
      int int0 = 105;
      int int1 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(105, 0, 0);
      int int2 = hypergeometricDistribution0.sample();
      hypergeometricDistribution0.reseedRandomGenerator(0);
      hypergeometricDistribution0.reseedRandomGenerator(0);
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double0 = hypergeometricDistribution0.probability(4096);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,675) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1675, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1178()  throws Throwable  {
    try {
      Well44497b well44497b0 = new Well44497b(570);
      Well512a well512a0 = new Well512a((long) 1052);
      byte[] byteArray0 = new byte[0];
      well512a0.nextBytes(byteArray0);
      double double0 = well512a0.nextDouble();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(4253915, 1746, 1746);
      int int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(1746, 4253915, 1052);
      double double1 = hypergeometricDistribution0.probability(4253915);
      double double2 = hypergeometricDistribution0.cumulativeProbability(570);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.cumulativeProbability(570);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test628()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(940, 0, 0);
      int[] intArray0 = hypergeometricDistribution0.sample(940);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.sample();
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.cumulativeProbability(940);
      int int3 = hypergeometricDistribution0.sample();
      hypergeometricDistribution0.reseedRandomGenerator((-3703L));
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      int int5 = hypergeometricDistribution0.solveInverseCumulativeProbability((-270.863424), 562, 940);
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-3,744)
      hypergeometricDistribution0.cumulativeProbability(0, (-3744));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test385()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(940, 0, 0);
      int[] intArray0 = hypergeometricDistribution0.sample(940);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.sample();
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.cumulativeProbability(940);
      int int3 = hypergeometricDistribution0.sample();
      hypergeometricDistribution0.reseedRandomGenerator((-3673L));
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      int int5 = hypergeometricDistribution0.solveInverseCumulativeProbability((-270.863424), 562, 940);
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-3,744)
      hypergeometricDistribution0.cumulativeProbability(0, (-3744));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test74()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(372, 372, 372);
      double double0 = hypergeometricDistribution0.cumulativeProbability(372);
      int int0 = 0;
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.cumulativeProbability((-678));
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (372) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(372, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test48()  throws Throwable  {
    try {
      int int0 = 1;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1045, 1, 1045);
      hypergeometricDistribution0.reseedRandomGenerator(1);
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(1);
      int int2 = hypergeometricDistribution0.getPopulationSize();
      double double0 = hypergeometricDistribution0.calculateNumericalVariance();
      double double1 = hypergeometricDistribution0.probability((-1399));
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,045) must be less than or equal to upper endpoint (1)
      hypergeometricDistribution0.cumulativeProbability(1045, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42()  throws Throwable  {
    try {
      int int0 = 1190;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1190, 1190, 1190);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.sample();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (0) must be less than or equal to upper endpoint (-2,899)
      hypergeometricDistribution0.cumulativeProbability(0, (-2899));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1886()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1794, 1794, 1399);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1794);
      hypergeometricDistribution0.reseedRandomGenerator(2063L);
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      int[] intArray0 = hypergeometricDistribution0.sample(1794);
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      boolean boolean1 = hypergeometricDistribution0.isSupportConnected();
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(11);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      Well19937a well19937a0 = new Well19937a(intArray0);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well19937a0, 1794, 1399, 1399);
      int int1 = hypergeometricDistribution1.getSampleSize();
      double double3 = hypergeometricDistribution1.getNumericalVariance();
      double double4 = hypergeometricDistribution0.probability(36);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,794) must be less than or equal to upper endpoint (1,399)
      hypergeometricDistribution1.cumulativeProbability(1794, 1399);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2464, 2464, 1138);
      int int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 2464, 319);
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      int int1 = hypergeometricDistribution0.sample();
      int[] intArray0 = hypergeometricDistribution0.sample(1293);
      int[] intArray1 = hypergeometricDistribution0.sample(131);
      boolean boolean1 = hypergeometricDistribution0.isSupportConnected();
      boolean boolean2 = hypergeometricDistribution0.isSupportConnected();
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(1138);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = hypergeometricDistribution0.getSampleSize();
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.probability(499);
      double double4 = hypergeometricDistribution0.getNumericalVariance();
      double double5 = hypergeometricDistribution0.probability(1138);
      double double6 = hypergeometricDistribution0.cumulativeProbability(1138);
      int int3 = hypergeometricDistribution0.sample();
      double double7 = hypergeometricDistribution0.probability(1138);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,138) must be less than or equal to upper endpoint (-548)
      hypergeometricDistribution0.cumulativeProbability(1138, (-548));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34_dup2()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(181, 181, 181);
      int int0 = hypergeometricDistribution0.sample();
      int int1 = hypergeometricDistribution0.sample();
      hypergeometricDistribution0.reseedRandomGenerator((-2429L));
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = hypergeometricDistribution0.sample();
      double double1 = hypergeometricDistribution0.probability(181);
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      int int5 = hypergeometricDistribution0.sample();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(181);
      int int6 = hypergeometricDistribution0.getSampleSize();
      int int7 = hypergeometricDistribution0.getSupportLowerBound();
      int int8 = hypergeometricDistribution0.solveInverseCumulativeProbability(1792.44768646, (-249), (-498));
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(181);
      double double4 = hypergeometricDistribution0.probability(181);
      hypergeometricDistribution0.reseedRandomGenerator(0L);
      double double5 = hypergeometricDistribution0.upperCumulativeProbability(2);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (423) must be less than or equal to upper endpoint (181)
      hypergeometricDistribution0.cumulativeProbability(423, 181);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60_dup1()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2437, 2437, 2437);
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,437) must be less than or equal to upper endpoint (-2,574)
      hypergeometricDistribution0.cumulativeProbability(2437, (-2574));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      int int0 = 2144;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2144, 0, 2144);
      int int1 = hypergeometricDistribution0.getSampleSize();
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (2,802) must be less than or equal to upper endpoint (2,144)
      hypergeometricDistribution0.cumulativeProbability(2802, 2144);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40_dup1()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1227, 1227, 1227);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(1.5811884868243975E-11);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int[] intArray0 = hypergeometricDistribution0.sample(1227);
      hypergeometricDistribution0.reseedRandomGenerator(1227);
      int int3 = hypergeometricDistribution0.sample();
      int int4 = hypergeometricDistribution0.getPopulationSize();
      int int5 = hypergeometricDistribution0.getSampleSize();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (699) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(699, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38_dup2()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(4378, 4378, 2);
      int int0 = hypergeometricDistribution0.sample();
      hypergeometricDistribution0.reseedRandomGenerator(4378);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(4378);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getPopulationSize();
      int int3 = hypergeometricDistribution0.getSampleSize();
      double double1 = hypergeometricDistribution0.probability(2);
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      int int5 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int6 = hypergeometricDistribution0.getSampleSize();
      double double2 = hypergeometricDistribution0.calculateNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(9193070505571053912L);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(2);
      double double4 = hypergeometricDistribution0.cumulativeProbability(4378);
      int int7 = 1;
      double double5 = hypergeometricDistribution0.upperCumulativeProbability(2);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32_dup2()  throws Throwable  {
    try {
      Well19937c well19937c0 = new Well19937c();
      int int0 = 0;
      long long0 = well19937c0.nextLong();
      well19937c0.setSeed(0);
      long long1 = well19937c0.nextLong();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well19937c0, 1417, 1417, 1417);
      double double0 = hypergeometricDistribution0.probability(0);
      long long2 = well19937c0.nextLong(1885L);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,417) must be less than or equal to upper endpoint (2)
      hypergeometricDistribution0.cumulativeProbability(1417, 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20_dup2()  throws Throwable  {
    try {
      int int0 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(437, 0, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(1.0);
      hypergeometricDistribution0.reseedRandomGenerator(437);
      int int2 = hypergeometricDistribution0.getSampleSize();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.cumulativeProbability(2052);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (437) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(437, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup1()  throws Throwable  {
    try {
      Well44497b well44497b0 = new Well44497b();
      double double0 = well44497b0.nextGaussian();
      int int0 = 2907;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497b0, 2907, 2907, 1);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.upperCumulativeProbability((-1));
      int int2 = hypergeometricDistribution0.sample();
      double double2 = well44497b0.nextDouble();
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      int int3 = hypergeometricDistribution0.getSampleSize();
      double double3 = well44497b0.nextGaussian();
      int int4 = hypergeometricDistribution0.getPopulationSize();
      int int5 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double4 = hypergeometricDistribution0.cumulativeProbability((-1));
      int int6 = hypergeometricDistribution0.getPopulationSize();
      float float0 = well44497b0.nextFloat();
      double double5 = hypergeometricDistribution0.upperCumulativeProbability((-30));
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1) must be less than or equal to upper endpoint (-30)
      hypergeometricDistribution0.cumulativeProbability(1, (-30));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test116()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 2615, 2615, 2615);
      double double0 = hypergeometricDistribution0.cumulativeProbability(2615);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,246) must be less than or equal to upper endpoint (-1,371)
      hypergeometricDistribution0.cumulativeProbability(1246, (-1371));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test82()  throws Throwable  {
    try {
      int int0 = 1302;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1302, 1, 1);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(1);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1) must be less than or equal to upper endpoint (-1)
      hypergeometricDistribution0.cumulativeProbability(1, (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test74_dup1()  throws Throwable  {
    try {
      int int0 = 1345;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1345, 1345, 1345);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      double double1 = hypergeometricDistribution0.probability(0);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int[] intArray0 = hypergeometricDistribution0.sample(1345);
      double double3 = hypergeometricDistribution0.probability(1345);
      int[] intArray1 = hypergeometricDistribution0.sample(588);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int int4 = 1836;
      double double4 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,836) must be less than or equal to upper endpoint (1,345)
      hypergeometricDistribution0.cumulativeProbability(1836, 1345);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test833()  throws Throwable  {
    try {
      int int0 = 1345;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1345, 1345, 1345);
      double double0 = hypergeometricDistribution0.probability(0);
      int[] intArray0 = hypergeometricDistribution0.sample(1345);
      int int1 = 588;
      int[] intArray1 = hypergeometricDistribution0.sample(588);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,836) must be less than or equal to upper endpoint (1,345)
      hypergeometricDistribution0.cumulativeProbability(1836, 1345);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test938()  throws Throwable  {
    try {
      int int0 = 1345;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1345, 1345, 1345);
      double double0 = hypergeometricDistribution0.probability(0);
      int[] intArray0 = hypergeometricDistribution0.sample(1345);
      int[] intArray1 = hypergeometricDistribution0.sample(588);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,836) must be less than or equal to upper endpoint (1,345)
      hypergeometricDistribution0.cumulativeProbability(1836, 1345);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test959()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(349, 72, 349);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability((-2797));
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(349, 0, 0);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double2 = hypergeometricDistribution0.probability(0);
      hypergeometricDistribution0.reseedRandomGenerator(0);
      int[] intArray0 = hypergeometricDistribution0.sample(72);
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      int[] intArray1 = hypergeometricDistribution0.sample(2);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (342) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(342, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1198()  throws Throwable  {
    try {
      int int0 = 1350;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1350, 1350, 0);
      int int1 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.probability((-1798));
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,350) must be less than or equal to upper endpoint (1,131)
      hypergeometricDistribution0.cumulativeProbability(1350, 1131);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      int int0 = 1020;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1020, 1020, 1020);
      hypergeometricDistribution0.reseedRandomGenerator(2047L);
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      hypergeometricDistribution0.reseedRandomGenerator(1020);
      int int2 = 1047;
      double double0 = hypergeometricDistribution0.probability(1047);
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int int4 = hypergeometricDistribution0.getPopulationSize();
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      int int6 = hypergeometricDistribution0.getSupportUpperBound();
      int int7 = hypergeometricDistribution0.getPopulationSize();
      int int8 = 2;
      int int9 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 1047, 2);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test796()  throws Throwable  {
    try {
      int int0 = 967;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(967, 967, 107);
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 2482, 967);
      int int2 = hypergeometricDistribution0.sample();
      int int3 = hypergeometricDistribution0.sample();
      hypergeometricDistribution0.reseedRandomGenerator(107);
      double double0 = hypergeometricDistribution0.getNumericalMean();
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (107) must be less than or equal to upper endpoint (-214)
      hypergeometricDistribution0.cumulativeProbability(107, (-214));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1568()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a();
      double double0 = well44497a0.nextGaussian();
      int int0 = 591;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 591, 591, 591);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(591, 57, 57);
      double double1 = hypergeometricDistribution1.getNumericalVariance();
      byte byte0 = (byte)0;
      int int1 = hypergeometricDistribution1.getNumberOfSuccesses();
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution1.probability(591);
      int int2 = 1328;
      int int3 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (454) must be less than or equal to upper endpoint (57)
      hypergeometricDistribution0.cumulativeProbability(454, 57);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42_dup1()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1836, 1836, 807);
      int int0 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.cumulativeProbability(807, 807);
      int int1 = hypergeometricDistribution0.getSampleSize();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,836) must be less than or equal to upper endpoint (0)
      hypergeometricDistribution0.cumulativeProbability(1836, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30_dup2()  throws Throwable  {
    try {
      int int0 = 2;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2, 2, 0);
      int int1 = hypergeometricDistribution0.sample();
      int int2 = 815;
      int int3 = 2175;
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,883) must be less than or equal to upper endpoint (1,041)
      hypergeometricDistribution0.cumulativeProbability(1883, 1041);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test966()  throws Throwable  {
    try {
      Well1024a well1024a0 = new Well1024a();
      int int0 = 1056;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well1024a0, 572, 572, 572);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.calculateNumericalVariance();
      int int1 = hypergeometricDistribution0.getPopulationSize();
      int[] intArray0 = hypergeometricDistribution0.sample(1056);
      // Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
      // lower endpoint (1,056) must be less than or equal to upper endpoint (572)
      hypergeometricDistribution0.cumulativeProbability(1056, 572);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}