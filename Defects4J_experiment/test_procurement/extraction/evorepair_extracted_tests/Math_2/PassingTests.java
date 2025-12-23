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

public class PassingTests {

public void test2713()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a(2456);
      long long0 = well512a0.nextLong((long) 2456);
      int int0 = 678;
      boolean boolean0 = well512a0.nextBoolean();
      boolean boolean1 = well512a0.nextBoolean();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well512a0, 1292, 244, 678);
      double double0 = well512a0.nextDouble();
      double double1 = well512a0.nextGaussian();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      float float0 = well512a0.nextFloat();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = hypergeometricDistribution0.sample();
      int int4 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int5 = (-1);
      double double3 = hypergeometricDistribution0.cumulativeProbability((-1));
      int int6 = (-1);
      int int7 = 659;
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution((-971), 0, 659);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2638()  throws Throwable  {
    try {
      int int0 = 10;
      int int1 = 122;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(659, 204, 122);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(122);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.sample();
      double double2 = hypergeometricDistribution0.cumulativeProbability(204);
      int int4 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int5 = (-1);
      double double3 = hypergeometricDistribution0.calculateNumericalVariance();
      Well44497b well44497b0 = new Well44497b(204);
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution(well44497b0, 10, 17, 204);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2392()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a(2456);
      long long0 = well512a0.nextLong((long) 2456);
      boolean boolean0 = well512a0.nextBoolean();
      boolean boolean1 = well512a0.nextBoolean();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well512a0, 1292, 244, 678);
      double double0 = well512a0.nextDouble();
      double double1 = well512a0.nextGaussian();
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      float float0 = well512a0.nextFloat();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.probability(222);
      double double3 = hypergeometricDistribution0.probability(1292);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      well512a0.setSeed(2456);
      double double4 = hypergeometricDistribution0.cumulativeProbability((-1274));
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)1;
      byteArray0[1] = (byte)2;
      byteArray0[2] = (byte)39;
      byteArray0[3] = (byte)37;
      byteArray0[4] = (byte)10;
      byteArray0[5] = (byte)32;
      well512a0.nextBytes(byteArray0);
      int int3 = hypergeometricDistribution0.sample();
      double double5 = hypergeometricDistribution0.probability(0);
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      double double6 = hypergeometricDistribution0.getNumericalMean();
      double double7 = hypergeometricDistribution0.upperCumulativeProbability(1481);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1816()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a(2456);
      long long0 = well512a0.nextLong((long) 2456);
      boolean boolean0 = well512a0.nextBoolean();
      boolean boolean1 = well512a0.nextBoolean();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well512a0, 1292, 244, 678);
      double double0 = well512a0.nextDouble();
      double double1 = well512a0.nextGaussian();
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      float float0 = well512a0.nextFloat();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.probability(222);
      double double3 = hypergeometricDistribution0.probability(1292);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      well512a0.setSeed(2456);
      double double4 = hypergeometricDistribution0.cumulativeProbability((-1274));
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)1;
      byteArray0[1] = (byte)2;
      byteArray0[2] = (byte)39;
      byteArray0[3] = (byte)37;
      byteArray0[4] = (byte)10;
      byteArray0[5] = (byte)32;
      well512a0.nextBytes(byteArray0);
      int int4 = hypergeometricDistribution0.sample();
      double double5 = hypergeometricDistribution0.probability(0);
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      double double6 = hypergeometricDistribution0.getNumericalMean();
      double double7 = hypergeometricDistribution0.upperCumulativeProbability(1481);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2081()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a(2468);
      long long0 = well512a0.nextLong((long) 2468);
      boolean boolean0 = well512a0.nextBoolean();
      boolean boolean1 = well512a0.nextBoolean();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well512a0, 1292, 244, 678);
      double double0 = well512a0.nextDouble();
      double double1 = well512a0.nextGaussian();
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      float float0 = well512a0.nextFloat();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.probability(222);
      double double3 = hypergeometricDistribution0.probability(1292);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      well512a0.setSeed(2468);
      double double4 = hypergeometricDistribution0.cumulativeProbability((-1274));
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)1;
      byteArray0[1] = (byte)2;
      byteArray0[2] = (byte)39;
      byteArray0[3] = (byte)37;
      byteArray0[4] = (byte)10;
      byteArray0[5] = (byte)32;
      well512a0.nextBytes(byteArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2334()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a(2468);
      long long0 = well512a0.nextLong((long) 2468);
      boolean boolean0 = well512a0.nextBoolean();
      boolean boolean1 = well512a0.nextBoolean();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well512a0, 1292, 244, 678);
      double double0 = well512a0.nextDouble();
      double double1 = well512a0.nextGaussian();
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      float float0 = well512a0.nextFloat();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.probability(222);
      double double3 = hypergeometricDistribution0.probability(1292);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      well512a0.setSeed(2468);
      double double4 = hypergeometricDistribution0.cumulativeProbability((-1274));
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)1;
      byteArray0[1] = (byte)2;
      byteArray0[2] = (byte)39;
      byteArray0[3] = (byte)37;
      byteArray0[4] = (byte)1;
      byteArray0[5] = (byte)32;
      well512a0.nextBytes(byteArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2663()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a(2468);
      long long0 = well512a0.nextLong((long) 2468);
      boolean boolean0 = well512a0.nextBoolean();
      boolean boolean1 = well512a0.nextBoolean();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well512a0, 1292, 244, 678);
      double double0 = well512a0.nextDouble();
      double double1 = well512a0.nextGaussian();
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      float float0 = well512a0.nextFloat();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.probability(222);
      double double3 = hypergeometricDistribution0.probability(1292);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      well512a0.setSeed(2468);
      double double4 = hypergeometricDistribution0.cumulativeProbability((-1274));
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)1;
      well512a0.nextBytes(byteArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2108()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2249, 99, 99);
      double double0 = hypergeometricDistribution0.cumulativeProbability(384, 2237);
      int[] intArray0 = new int[0];
      Well44497b well44497b0 = new Well44497b(intArray0);
      double double1 = hypergeometricDistribution0.probability(2);
      double double2 = hypergeometricDistribution0.getNumericalMean();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(384);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3072()  throws Throwable  {
    try {
      int int0 = 188;
      MersenneTwister mersenneTwister0 = new MersenneTwister(188);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(mersenneTwister0, 188, 188, 188);
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int[] intArray0 = hypergeometricDistribution0.sample(1265);
      double double0 = hypergeometricDistribution0.cumulativeProbability(188);
      int int3 = 0;
      float float0 = mersenneTwister0.nextFloat();
      float float1 = mersenneTwister0.nextFloat();
      double double1 = hypergeometricDistribution0.probability(0);
      int int4 = hypergeometricDistribution0.getSampleSize();
      int int5 = hypergeometricDistribution0.getPopulationSize();
      int int6 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(188);
      int int7 = hypergeometricDistribution0.sample();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(1265);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5262()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a();
      well44497a0.setSeed((long) 1398);
      byte[] byteArray0 = new byte[3];
      byteArray0[0] = (byte)77;
      double double0 = well44497a0.nextDouble();
      byteArray0[1] = (byte) (-9);
      well44497a0.nextBytes(byteArray0);
      well44497a0.clear();
      double double1 = well44497a0.nextDouble();
      well44497a0.setSeed((-514L));
      well44497a0.setSeed(8);
      byteArray0[2] = (byte)86;
      well44497a0.clear();
      int int0 = well44497a0.nextInt(2);
      well44497a0.nextBytes(byteArray0);
      well44497a0.clear();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 1398, 107, 285);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = hypergeometricDistribution0.sample();
      double double2 = hypergeometricDistribution0.cumulativeProbability(505);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(19);
      double double4 = hypergeometricDistribution0.getNumericalVariance();
      int[] intArray0 = hypergeometricDistribution0.sample(2);
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution(0, 1277, 2048);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4332()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a();
      well44497a0.setSeed((long) 1398);
      byte[] byteArray0 = new byte[3];
      byteArray0[0] = (byte)77;
      double double0 = well44497a0.nextDouble();
      byteArray0[1] = (byte) (-9);
      well44497a0.nextBytes(byteArray0);
      well44497a0.clear();
      double double1 = well44497a0.nextDouble();
      well44497a0.setSeed((-514L));
      well44497a0.setSeed(8);
      byteArray0[2] = (byte)86;
      well44497a0.clear();
      int int0 = well44497a0.nextInt(2);
      well44497a0.nextBytes(byteArray0);
      well44497a0.clear();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 1398, 107, 285);
      double double2 = hypergeometricDistribution0.cumulativeProbability(107);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability((byte)25);
      boolean boolean0 = well44497a0.nextBoolean();
      double double4 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample((int) (byte)97);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6578()  throws Throwable  {
    try {
      int int0 = 2816;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2816, 190, 1472);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2816);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = hypergeometricDistribution0.getPopulationSize();
      double double2 = hypergeometricDistribution0.getNumericalMean();
      hypergeometricDistribution0.reseedRandomGenerator(1472);
      hypergeometricDistribution0.reseedRandomGenerator(2816);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(190);
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(190);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(1472);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6250()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2816, 190, 1472);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2816);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.getPopulationSize();
      double double2 = hypergeometricDistribution0.getNumericalMean();
      hypergeometricDistribution0.reseedRandomGenerator(1472);
      hypergeometricDistribution0.reseedRandomGenerator(2816);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(190);
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(190);
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2816);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5469()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2816, 190, 1472);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2816);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.getPopulationSize();
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.getNumericalMean();
      hypergeometricDistribution0.reseedRandomGenerator(1472);
      hypergeometricDistribution0.reseedRandomGenerator(2816);
      double double4 = hypergeometricDistribution0.probability(190);
      double double5 = hypergeometricDistribution0.upperCumulativeProbability(190);
      boolean boolean0 = hypergeometricDistribution0.isSupportConnected();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2816);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2176()  throws Throwable  {
    try {
      Well1024a well1024a0 = new Well1024a(2);
      well1024a0.setSeed((long) 2);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1328, 16, 16);
      double double0 = hypergeometricDistribution0.cumulativeProbability(2);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(16, 2, 2);
      int int0 = hypergeometricDistribution1.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int int4 = hypergeometricDistribution1.sample();
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(192);
      HypergeometricDistribution hypergeometricDistribution2 = null;
      hypergeometricDistribution2 = new HypergeometricDistribution((-501), 16, (-147));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test94()  throws Throwable  {
    try {
      MersenneTwister mersenneTwister0 = new MersenneTwister((-971L));
      int[] intArray0 = new int[1];
      intArray0[0] = 2;
      mersenneTwister0.setSeed(intArray0);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(mersenneTwister0, 2, 2, 2);
      int int0 = hypergeometricDistribution0.getSampleSize();
      boolean boolean0 = mersenneTwister0.nextBoolean();
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int2 = mersenneTwister0.nextInt();
      int int3 = hypergeometricDistribution0.getPopulationSize();
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int4 = hypergeometricDistribution0.getNumberOfSuccesses();
      mersenneTwister0.clear();
      double double1 = hypergeometricDistribution0.probability(0);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.cumulativeProbability(2);
      // Declared exception: org.apache.commons.math3.exception.NotStrictlyPositiveException
      // 0 is smaller than, or equal to, the minimum (0)
      mersenneTwister0.nextInt(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3200()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a((-1L));
      int int0 = 667;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(883, 667, 224);
      int int1 = hypergeometricDistribution0.sample();
      int int2 = 2;
      double double0 = hypergeometricDistribution0.cumulativeProbability((-5686), 2);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3150()  throws Throwable  {
    try {
      MersenneTwister mersenneTwister0 = new MersenneTwister(22);
      mersenneTwister0.setSeed((long) 22);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(mersenneTwister0, 1295, 308, 308);
      int int0 = hypergeometricDistribution0.sample();
      mersenneTwister0.setSeed((-7));
      int int1 = hypergeometricDistribution0.getPopulationSize();
      double double0 = hypergeometricDistribution0.cumulativeProbability(22, 903);
      double double1 = hypergeometricDistribution0.probability(1077);
      double double2 = hypergeometricDistribution0.getNumericalMean();
      int int2 = hypergeometricDistribution0.getPopulationSize();
      mersenneTwister0.clear();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3046()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a((-1L));
      int int0 = 871;
      int int1 = 208;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(871, 667, 208);
      double double0 = hypergeometricDistribution0.cumulativeProbability(871);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(104);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2809()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a((-1L));
      int int0 = 208;
      int int1 = 667;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(883, 667, 208);
      int int2 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.cumulativeProbability((-5686), 2);
      double double1 = hypergeometricDistribution0.cumulativeProbability(667);
      int int3 = hypergeometricDistribution0.getSampleSize();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2701()  throws Throwable  {
    try {
      int int0 = 883;
      int int1 = 667;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(883, 667, 208);
      int int2 = hypergeometricDistribution0.inverseCumulativeProbability(1.178204606523101E-7);
      double double0 = hypergeometricDistribution0.cumulativeProbability(2703);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(208);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2781()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a((-1L));
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(883, 683, 208);
      double double0 = hypergeometricDistribution0.cumulativeProbability((-5686), 2);
      double double1 = hypergeometricDistribution0.cumulativeProbability(683);
      int int0 = hypergeometricDistribution0.getSampleSize();
      int int1 = hypergeometricDistribution0.sample();
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well44497a0, 683, 161, 161);
      double double2 = hypergeometricDistribution0.cumulativeProbability((-2279), 1000);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(3242, 3242, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability((-3127), 1644);
      double double1 = hypergeometricDistribution0.cumulativeProbability(3242);
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(0);
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(0);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      hypergeometricDistribution0.reseedRandomGenerator((-161L));
      int int3 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int4 = hypergeometricDistribution0.getSampleSize();
      int[] intArray0 = hypergeometricDistribution0.sample(291);
      int int5 = (-1515);
      // Undeclared exception: org.apache.commons.math3.exception.NotStrictlyPositiveException
      // number of samples (-1,729)
      hypergeometricDistribution0.sample((-1729));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28()  throws Throwable  {
    try {
      int int0 = 685;
      int int1 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(685, 0, 0);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      double double0 = hypergeometricDistribution0.cumulativeProbability(685);
      hypergeometricDistribution0.reseedRandomGenerator(647L);
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      int int4 = 0;
      // Declared exception: org.apache.commons.math3.exception.OutOfRangeException
      // 647 out of [0, 1] range
      hypergeometricDistribution0.inverseCumulativeProbability(647L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2683()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2320, 2320, 517);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(517);
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0);
      Well44497a well44497a0 = new Well44497a(0L);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well44497a0, 517, 517, 517);
      double double1 = hypergeometricDistribution1.getNumericalMean();
      double double2 = hypergeometricDistribution1.cumulativeProbability(517, 2200);
      Well44497b well44497b0 = new Well44497b((int[]) null);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      HypergeometricDistribution hypergeometricDistribution2 = new HypergeometricDistribution(2474, 722, 517);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution2.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2483()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2320, 2320, 524);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(524);
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0);
      Well44497a well44497a0 = new Well44497a(0L);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well44497a0, 524, 524, 524);
      double double1 = hypergeometricDistribution1.getNumericalMean();
      double double2 = hypergeometricDistribution1.cumulativeProbability(524, 2200);
      Well44497b well44497b0 = new Well44497b((int[]) null);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      HypergeometricDistribution hypergeometricDistribution2 = new HypergeometricDistribution(2474, 722, 524);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution2.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20()  throws Throwable  {
    try {
      int int0 = 1116;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1116, 1116, 1116);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      int int1 = 3268;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(3268);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1937()  throws Throwable  {
    try {
      int int0 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 3666, 0, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.0, 0, (-1177));
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      hypergeometricDistribution0.sample(429);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1759()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 3624, 0, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = hypergeometricDistribution0.solveInverseCumulativeProbability(0, 1, 1118);
      int int3 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int4 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.0, 0, (-1188));
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      hypergeometricDistribution0.sample(429);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2809_dup1()  throws Throwable  {
    try {
      int int0 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 3666, 0, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.0, 0, (-1177));
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      hypergeometricDistribution0.sample(429);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2351()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a((long) 2);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 1549, 1549, 2);
      int int0 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.inverseCumulativeProbability(0);
      double double2 = hypergeometricDistribution0.probability(1221);
      int int4 = hypergeometricDistribution0.getNumberOfSuccesses();
      well44497a0.clear();
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(2);
      double double4 = hypergeometricDistribution0.calculateNumericalVariance();
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      int int6 = hypergeometricDistribution0.sample();
      int int7 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int8 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, (-1620), 1549);
      well44497a0.clear();
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(380, 2, 2);
      double double5 = hypergeometricDistribution1.getNumericalMean();
      int int9 = hypergeometricDistribution0.getSupportLowerBound();
      double double6 = hypergeometricDistribution0.cumulativeProbability(863);
      int int10 = hypergeometricDistribution1.getNumberOfSuccesses();
      double double7 = hypergeometricDistribution0.cumulativeProbability(2);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2755);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2283()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 3624, 0, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = (-1188);
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.0, 0, (-1188));
      int int4 = 429;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      hypergeometricDistribution0.sample(429);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2111()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 3624, 0, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = (-1188);
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.0, 0, (-1188));
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      hypergeometricDistribution0.sample(429);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1370()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a((long) 2);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 1549, 1549, 2);
      int int0 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.inverseCumulativeProbability(0);
      double double2 = hypergeometricDistribution0.probability(1221);
      int int4 = hypergeometricDistribution0.getNumberOfSuccesses();
      well44497a0.clear();
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(2);
      double double4 = hypergeometricDistribution0.calculateNumericalVariance();
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      int int6 = hypergeometricDistribution0.sample();
      int int7 = hypergeometricDistribution0.getNumberOfSuccesses();
      well44497a0.clear();
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(380, 2, 2);
      double double5 = hypergeometricDistribution1.getNumericalMean();
      int int8 = hypergeometricDistribution0.getSupportLowerBound();
      double double6 = hypergeometricDistribution0.cumulativeProbability(863);
      int int9 = hypergeometricDistribution1.getNumberOfSuccesses();
      double double7 = hypergeometricDistribution0.cumulativeProbability(2);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2755);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 3666, 0, 0);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.0, 0, (-1177));
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      hypergeometricDistribution0.sample(429);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3776()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      int int0 = 0;
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.inverseCumulativeProbability(1.1740089468291563E-7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3607()  throws Throwable  {
    try {
      int int0 = 1779;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 919, 919);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(275);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.inverseCumulativeProbability(1.1740089468291563E-7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3413()  throws Throwable  {
    try {
      int int0 = 895;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      int int1 = (-1);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.inverseCumulativeProbability(1.1740089468291563E-7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test778()  throws Throwable  {
    try {
      int int0 = 1779;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      int int1 = 0;
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.inverseCumulativeProbability(1.1740089468291563E-7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4085()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      int int0 = (-1);
      int int1 = 0;
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      ISAACRandom iSAACRandom0 = new ISAACRandom();
      float float0 = iSAACRandom0.nextFloat();
      int int2 = hypergeometricDistribution0.solveInverseCumulativeProbability((-3120.92753190523), 1779, 169);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(157);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3853()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int[] intArray0 = new int[1];
      intArray0[0] = 895;
      ISAACRandom iSAACRandom0 = new ISAACRandom(intArray0);
      float float0 = iSAACRandom0.nextFloat();
      int int0 = 157;
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(1779, 157, (-3161));
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(1296);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3736()  throws Throwable  {
    try {
      int int0 = 1779;
      int int1 = 895;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = hypergeometricDistribution0.inverseCumulativeProbability(1.0);
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int int4 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int5 = hypergeometricDistribution0.getPopulationSize();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(0);
      int int6 = 916;
      double double4 = hypergeometricDistribution0.cumulativeProbability(916);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3536()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.cumulativeProbability((-1), (-1));
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.probability(472);
      int int0 = hypergeometricDistribution0.getPopulationSize();
      double double4 = hypergeometricDistribution0.getNumericalMean();
      double double5 = hypergeometricDistribution0.calculateNumericalVariance();
      double double6 = hypergeometricDistribution0.upperCumulativeProbability(0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3335()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.probability(472);
      int int0 = hypergeometricDistribution0.getPopulationSize();
      double double4 = hypergeometricDistribution0.getNumericalMean();
      double double5 = hypergeometricDistribution0.calculateNumericalVariance();
      double double6 = hypergeometricDistribution0.upperCumulativeProbability(0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3140()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.probability(472);
      int int0 = hypergeometricDistribution0.getPopulationSize();
      double double4 = hypergeometricDistribution0.getNumericalMean();
      double double5 = hypergeometricDistribution0.upperCumulativeProbability(0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3112()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      hypergeometricDistribution0.reseedRandomGenerator(0L);
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int3 = hypergeometricDistribution0.getPopulationSize();
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(1779);
      hypergeometricDistribution0.reseedRandomGenerator(0L);
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(1779);
      double double5 = hypergeometricDistribution0.cumulativeProbability((-3803));
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3088()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int3 = hypergeometricDistribution0.getPopulationSize();
      double double2 = hypergeometricDistribution0.upperCumulativeProbability(895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(0);
      int int4 = 916;
      double double4 = hypergeometricDistribution0.cumulativeProbability(916);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3033()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.probability(472);
      int int0 = hypergeometricDistribution0.getPopulationSize();
      double double4 = hypergeometricDistribution0.getNumericalMean();
      double double5 = hypergeometricDistribution0.calculateNumericalVariance();
      double double6 = hypergeometricDistribution0.upperCumulativeProbability(0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2940()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      ISAACRandom iSAACRandom0 = new ISAACRandom();
      float float0 = iSAACRandom0.nextFloat();
      int int0 = hypergeometricDistribution0.solveInverseCumulativeProbability((-3120.92753190523), 1779, 169);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(157);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2765()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      hypergeometricDistribution0.reseedRandomGenerator(0L);
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int2 = hypergeometricDistribution0.getPopulationSize();
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double4 = hypergeometricDistribution0.cumulativeProbability(916);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3629()  throws Throwable  {
    try {
      int int0 = 1779;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      int int1 = 0;
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      Well44497a well44497a0 = new Well44497a((long) 895);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well44497a0, 384, 157, 0);
      int int2 = hypergeometricDistribution1.solveInverseCumulativeProbability((-2758.79877), 1637, 531);
      int int3 = 1794;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution1.sample(1794);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3325()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      Well44497a well44497a0 = new Well44497a((long) 895);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well44497a0, 384, 157, 0);
      int int0 = hypergeometricDistribution1.solveInverseCumulativeProbability((-2758.79877), 1637, 531);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution1.sample(1794);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10()  throws Throwable  {
    try {
      int int0 = 1779;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1779, 895, 895);
      hypergeometricDistribution0.reseedRandomGenerator(1779);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.inverseCumulativeProbability(1.1740089468291563E-7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2604()  throws Throwable  {
    try {
      int[] intArray0 = new int[6];
      intArray0[0] = 0;
      intArray0[1] = 2498;
      intArray0[2] = 2278;
      intArray0[3] = 1689;
      intArray0[4] = (-4372);
      intArray0[5] = 545;
      Well44497a well44497a0 = new Well44497a(intArray0);
      double double0 = well44497a0.nextDouble();
      float float0 = well44497a0.nextFloat();
      well44497a0.clear();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 2278, 545, 265);
      well44497a0.setSeed(3313);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      long long0 = well44497a0.nextLong((long) 2498);
      int int0 = hypergeometricDistribution0.getSampleSize();
      double double2 = hypergeometricDistribution0.probability(265);
      well44497a0.clear();
      hypergeometricDistribution0.reseedRandomGenerator(0);
      double double3 = hypergeometricDistribution0.probability(3313);
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(265);
      int int1 = hypergeometricDistribution0.sample();
      double double5 = hypergeometricDistribution0.cumulativeProbability(1504, 2278);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1411()  throws Throwable  {
    try {
      int[] intArray0 = new int[6];
      intArray0[0] = 0;
      intArray0[1] = 2498;
      intArray0[2] = 2278;
      intArray0[3] = 1689;
      intArray0[4] = (-4372);
      int int0 = 545;
      intArray0[5] = 545;
      Well44497a well44497a0 = new Well44497a(intArray0);
      double double0 = well44497a0.nextDouble();
      float float0 = well44497a0.nextFloat();
      well44497a0.clear();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 2278, 545, 265);
      well44497a0.setSeed(3313);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      long long0 = well44497a0.nextLong((long) 2498);
      int int1 = hypergeometricDistribution0.getSampleSize();
      double double2 = hypergeometricDistribution0.probability(265);
      well44497a0.clear();
      hypergeometricDistribution0.reseedRandomGenerator(0);
      double double3 = hypergeometricDistribution0.probability(3313);
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(265);
      int int2 = hypergeometricDistribution0.sample();
      int int3 = 0;
      double double5 = hypergeometricDistribution0.cumulativeProbability(1504, 2278);
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1800()  throws Throwable  {
    try {
      int[] intArray0 = new int[6];
      intArray0[0] = 0;
      intArray0[1] = 2498;
      intArray0[2] = 2278;
      intArray0[3] = 1689;
      intArray0[4] = (-4372);
      intArray0[5] = 545;
      Well44497a well44497a0 = new Well44497a(intArray0);
      double double0 = well44497a0.nextGaussian();
      double double1 = well44497a0.nextDouble();
      float float0 = well44497a0.nextFloat();
      well44497a0.clear();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 2278, 545, 265);
      well44497a0.setSeed(3313);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      long long0 = well44497a0.nextLong((long) 2498);
      int int0 = hypergeometricDistribution0.getSampleSize();
      double double3 = hypergeometricDistribution0.probability(265);
      well44497a0.clear();
      hypergeometricDistribution0.reseedRandomGenerator(0);
      double double4 = hypergeometricDistribution0.probability(3313);
      double double5 = hypergeometricDistribution0.upperCumulativeProbability(265);
      int int1 = hypergeometricDistribution0.sample();
      double double6 = hypergeometricDistribution0.cumulativeProbability(1504, 2278);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2270()  throws Throwable  {
    try {
      int[] intArray0 = new int[6];
      intArray0[0] = 0;
      intArray0[1] = 2498;
      intArray0[2] = 2278;
      intArray0[3] = 1689;
      intArray0[4] = (-4352);
      intArray0[5] = (-4352);
      Well44497a well44497a0 = new Well44497a(intArray0);
      double double0 = well44497a0.nextDouble();
      float float0 = well44497a0.nextFloat();
      well44497a0.clear();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 2278, 545, 265);
      well44497a0.setSeed(3313);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      long long0 = well44497a0.nextLong((long) 2498);
      int int0 = hypergeometricDistribution0.getSampleSize();
      double double2 = hypergeometricDistribution0.probability(265);
      well44497a0.clear();
      hypergeometricDistribution0.reseedRandomGenerator(0);
      double double3 = hypergeometricDistribution0.probability(3313);
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(265);
      int int1 = hypergeometricDistribution0.sample();
      double double5 = hypergeometricDistribution0.cumulativeProbability(1504, 2278);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3138()  throws Throwable  {
    try {
      int[] intArray0 = new int[6];
      intArray0[0] = 0;
      intArray0[1] = 2498;
      intArray0[2] = 2278;
      intArray0[4] = (-4372);
      Well44497a well44497a0 = new Well44497a(intArray0);
      double double0 = well44497a0.nextDouble();
      float float0 = well44497a0.nextFloat();
      well44497a0.clear();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497a0, 2278, 545, 265);
      well44497a0.setSeed(3313);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      long long0 = well44497a0.nextLong((long) 2498);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(2498, 77, (-291));
      double double2 = hypergeometricDistribution0.cumulativeProbability(2131, 2672);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3574()  throws Throwable  {
    try {
      int int0 = 2278;
      int int1 = 6;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2278, 2278, 6);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2278);
      int int2 = (-2579);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-2579));
      hypergeometricDistribution0.reseedRandomGenerator(4499201580859401L);
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(2278, (-25), (-25));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      double double4 = hypergeometricDistribution0.probability(6);
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      int[] intArray0 = new int[8];
      intArray0[0] = 6;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2278);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3361()  throws Throwable  {
    try {
      int int0 = 2278;
      int int1 = 6;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2278, 2278, 6);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2278);
      int int2 = (-2579);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-2579));
      hypergeometricDistribution0.reseedRandomGenerator(4499201580859401L);
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(2278, (-25), (-25));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      double double4 = hypergeometricDistribution0.cumulativeProbability((-2510));
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      int[] intArray0 = new int[8];
      intArray0[0] = 6;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2278);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3394()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2278, 2278, 6);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.cumulativeProbability((-2579));
      hypergeometricDistribution0.reseedRandomGenerator(4499201580859392L);
      int int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(2278, (-25), (-25));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double4 = hypergeometricDistribution0.cumulativeProbability((-2510));
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int[] intArray0 = new int[8];
      intArray0[0] = 6;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2278);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1515()  throws Throwable  {
    try {
      int int0 = 2278;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2278, 2278, 6);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = (-2579);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-2579));
      hypergeometricDistribution0.reseedRandomGenerator(4499201580859392L);
      int int2 = (-25);
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(2278, (-25), (-25));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      double double4 = hypergeometricDistribution0.cumulativeProbability((-2510));
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      int[] intArray0 = new int[8];
      intArray0[0] = 6;
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2278);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(648, 110, 648);
      int int0 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.cumulativeProbability(110, 110);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      int[] intArray0 = hypergeometricDistribution0.sample(648);
      // Declared exception: org.apache.commons.math3.exception.OutOfRangeException
      // 915.57 out of [0, 1] range
      hypergeometricDistribution0.inverseCumulativeProbability(915.5704);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2511()  throws Throwable  {
    try {
      Well19937c well19937c0 = new Well19937c(1376);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well19937c0, 1376, 1376, 1286);
      well19937c0.setSeed(1828);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1828);
      double double1 = hypergeometricDistribution0.probability(1376);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      float float0 = well19937c0.nextFloat();
      well19937c0.setSeed(1376);
      int int0 = hypergeometricDistribution0.sample();
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(1376);
      int[] intArray0 = hypergeometricDistribution0.sample(1828);
      double double4 = hypergeometricDistribution0.probability(101);
      double double5 = hypergeometricDistribution0.getNumericalVariance();
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution(well19937c0, 1376, 1286, (-804));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72()  throws Throwable  {
    try {
      int int0 = 1782;
      Well44497b well44497b0 = new Well44497b(1782);
      long long0 = well44497b0.nextLong();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497b0, 1782, 0, 0);
      float float0 = well44497b0.nextFloat();
      int int1 = hypergeometricDistribution0.sample();
      int int2 = 0;
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(1);
      long long1 = well44497b0.nextLong();
      float float1 = well44497b0.nextFloat();
      double double1 = hypergeometricDistribution0.cumulativeProbability(0);
      // Undeclared exception: org.apache.commons.math3.exception.NotStrictlyPositiveException
      // number of samples (0)
      hypergeometricDistribution0.sample(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5768()  throws Throwable  {
    try {
      int int0 = 4266;
      int int1 = 85;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(4266, 85, 1873);
      double double0 = hypergeometricDistribution0.probability((-1922));
      hypergeometricDistribution0.reseedRandomGenerator(1873);
      double double1 = hypergeometricDistribution0.cumulativeProbability(1873, 1873);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = (-1892);
      double double3 = hypergeometricDistribution0.getNumericalMean();
      double double4 = hypergeometricDistribution0.upperCumulativeProbability((-1922));
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(1535);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4625()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(3173, 230, 604);
      int[] intArray0 = hypergeometricDistribution0.sample(2);
      hypergeometricDistribution0.reseedRandomGenerator((-1660L));
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double0 = hypergeometricDistribution0.cumulativeProbability(2);
      int int2 = hypergeometricDistribution0.getPopulationSize();
      int int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 230, 604);
      int int4 = hypergeometricDistribution0.getSampleSize();
      double double1 = hypergeometricDistribution0.probability(0);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3771()  throws Throwable  {
    try {
      byte[] byteArray0 = new byte[6];
      byteArray0[1] = (byte)0;
      byteArray0[1] = (byte)26;
      byteArray0[2] = (byte) (-1);
      byteArray0[3] = (byte)0;
      byteArray0[4] = (byte) (-32);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(2176, 796, (byte)26);
      int int0 = hypergeometricDistribution0.sample();
      int int1 = hypergeometricDistribution0.solveInverseCumulativeProbability((byte)0, (-1352), (byte)26);
      int int2 = hypergeometricDistribution0.getSampleSize();
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(317);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      double double2 = hypergeometricDistribution0.probability((-2773));
      double double3 = hypergeometricDistribution0.cumulativeProbability(26);
      double double4 = hypergeometricDistribution0.getNumericalMean();
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution((byte)26, (-1542), 2254);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3084()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(3173, 230, 604);
      int[] intArray0 = hypergeometricDistribution0.sample(2);
      hypergeometricDistribution0.reseedRandomGenerator((-1660L));
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double0 = hypergeometricDistribution0.cumulativeProbability(2);
      int int2 = hypergeometricDistribution0.getPopulationSize();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(72, 72, 2);
      int int0 = hypergeometricDistribution0.sample();
      int[] intArray0 = hypergeometricDistribution0.sample(2);
      hypergeometricDistribution0.reseedRandomGenerator((-1481L));
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double0 = hypergeometricDistribution0.cumulativeProbability(2);
      int int3 = 1340;
      double double1 = hypergeometricDistribution0.cumulativeProbability(1340);
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int4 = 961;
      // Undeclared exception: org.apache.commons.math3.exception.NotStrictlyPositiveException
      // number of samples (0)
      hypergeometricDistribution0.sample(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32_dup1()  throws Throwable  {
    try {
      int int0 = 2507;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 2507, 0, 0);
      int int1 = hypergeometricDistribution0.inverseCumulativeProbability(1.965737856765605E-94);
      double double0 = hypergeometricDistribution0.cumulativeProbability(0);
      int int2 = 0;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4293()  throws Throwable  {
    try {
      RandomGenerator randomGenerator0 = null;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 4736, 4736, 4736);
      double double0 = hypergeometricDistribution0.cumulativeProbability(4736);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double2 = hypergeometricDistribution0.cumulativeProbability(4736);
      double double3 = hypergeometricDistribution0.getNumericalMean();
      Well19937c well19937c0 = new Well19937c((int[]) null);
      double double4 = well19937c0.nextGaussian();
      double double5 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = hypergeometricDistribution0.solveInverseCumulativeProbability(4736.0, 4736, (-2924));
      boolean boolean0 = well19937c0.nextBoolean();
      well19937c0.setSeed(4736);
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      int int4 = well19937c0.nextInt(1412);
      double double6 = hypergeometricDistribution0.getNumericalVariance();
      int int5 = 642;
      double double7 = hypergeometricDistribution0.upperCumulativeProbability(642);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4505()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1581, 1581, 1581);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1581);
      int[] intArray0 = hypergeometricDistribution0.sample(1581);
      int int0 = hypergeometricDistribution0.getSupportLowerBound();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSampleSize();
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(1581, 1581, 1581);
      double double1 = hypergeometricDistribution1.getNumericalVariance();
      int int3 = hypergeometricDistribution1.getSupportLowerBound();
      int int4 = 289;
      int[] intArray1 = hypergeometricDistribution0.sample(289);
      double double2 = hypergeometricDistribution1.upperCumulativeProbability(1581);
      int int5 = hypergeometricDistribution0.getPopulationSize();
      double double3 = hypergeometricDistribution1.getNumericalVariance();
      int int6 = hypergeometricDistribution0.getSupportUpperBound();
      int int7 = hypergeometricDistribution0.getSampleSize();
      int int8 = hypergeometricDistribution0.getPopulationSize();
      int int9 = 1349;
      HypergeometricDistribution hypergeometricDistribution2 = null;
      hypergeometricDistribution2 = new HypergeometricDistribution((-1772), 1349, 3918);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3773()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 4736, 4736, 4736);
      double double0 = hypergeometricDistribution0.cumulativeProbability(4736);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSampleSize();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(4736, 1365, 3948);
      int int3 = hypergeometricDistribution1.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.probability((-682));
      ISAACRandom iSAACRandom0 = new ISAACRandom(1365);
      int[] intArray0 = new int[0];
      iSAACRandom0.setSeed(intArray0);
      double double3 = iSAACRandom0.nextGaussian();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution1.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2406()  throws Throwable  {
    try {
      int int0 = 1581;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1575, 1539, 1539);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1581);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(1581);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test250()  throws Throwable  {
    try {
      int int0 = 1581;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1581, 1581, 1581);
      double double0 = hypergeometricDistribution0.cumulativeProbability(1581);
      int[] intArray0 = hypergeometricDistribution0.sample(1581);
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.cumulativeProbability(1581);
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      int int3 = hypergeometricDistribution0.sample();
      double double2 = hypergeometricDistribution0.calculateNumericalVariance();
      // Declared exception: org.apache.commons.math3.exception.OutOfRangeException
      // 1,581 out of [0, 1] range
      hypergeometricDistribution0.inverseCumulativeProbability(1581);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      Well19937c well19937c0 = new Well19937c();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well19937c0, 351, 351, 351);
      boolean boolean0 = well19937c0.nextBoolean();
      double double0 = hypergeometricDistribution0.getNumericalMean();
      double double1 = hypergeometricDistribution0.cumulativeProbability(351);
      double double2 = hypergeometricDistribution0.getNumericalMean();
      double double3 = well19937c0.nextGaussian();
      int int0 = hypergeometricDistribution0.solveInverseCumulativeProbability((-2.738246981762776E132), (-1785), (-209));
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      // Declared exception: org.apache.commons.math3.exception.NotStrictlyPositiveException
      // -209 is smaller than, or equal to, the minimum (0)
      well19937c0.nextInt((-209));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution((RandomGenerator) null, 4736, 4736, 4736);
      double double0 = hypergeometricDistribution0.cumulativeProbability(4736);
      int int0 = hypergeometricDistribution0.getSupportUpperBound();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.getSampleSize();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int4 = hypergeometricDistribution0.getSupportLowerBound();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(4736);
      double double5 = hypergeometricDistribution0.upperCumulativeProbability((-2774));
      int int5 = hypergeometricDistribution0.getPopulationSize();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      hypergeometricDistribution0.reseedRandomGenerator(4736);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3117()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1015, 1015, 0);
      int[] intArray0 = hypergeometricDistribution0.sample(1015);
      double double0 = hypergeometricDistribution0.probability(0);
      int int0 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.probability((-1246));
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      int int3 = 870;
      int[] intArray1 = hypergeometricDistribution0.sample(870);
      double double2 = hypergeometricDistribution0.cumulativeProbability(870);
      double double3 = hypergeometricDistribution0.probability(0);
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution((-1246), (-1246), (-1016));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3071()  throws Throwable  {
    try {
      int int0 = 1015;
      int int1 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1015, 1015, 0);
      int[] intArray0 = hypergeometricDistribution0.sample(1015);
      double double0 = hypergeometricDistribution0.probability(0);
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.probability((-1246));
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      int[] intArray1 = hypergeometricDistribution0.sample(870);
      double double2 = hypergeometricDistribution0.cumulativeProbability(870);
      double double3 = hypergeometricDistribution0.probability(0);
      int int5 = 1372;
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution((-1246), (-1246), 1372);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3065()  throws Throwable  {
    try {
      int int0 = 1015;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1015, 1015, 0);
      int[] intArray0 = hypergeometricDistribution0.sample(1015);
      double double0 = hypergeometricDistribution0.probability(0);
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.probability((-1246));
      int int3 = hypergeometricDistribution0.getSupportUpperBound();
      int[] intArray1 = hypergeometricDistribution0.sample(870);
      double double2 = hypergeometricDistribution0.cumulativeProbability(870);
      double double3 = hypergeometricDistribution0.probability(0);
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution((-1246), (-1246), 1372);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2945()  throws Throwable  {
    try {
      int int0 = 1015;
      int int1 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1015, 1015, 0);
      int[] intArray0 = hypergeometricDistribution0.sample(1015);
      double double0 = hypergeometricDistribution0.probability(0);
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.probability((-1246));
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      int[] intArray1 = hypergeometricDistribution0.sample(870);
      double double2 = hypergeometricDistribution0.cumulativeProbability(870);
      double double3 = hypergeometricDistribution0.probability(0);
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution((-1246), (-1246), 1372);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2385()  throws Throwable  {
    try {
      int int0 = 1015;
      int int1 = 0;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1015, 1015, 0);
      int[] intArray0 = hypergeometricDistribution0.sample(1015);
      double double0 = hypergeometricDistribution0.probability(0);
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double1 = hypergeometricDistribution0.probability((-1246));
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      int[] intArray1 = hypergeometricDistribution0.sample(870);
      double double2 = hypergeometricDistribution0.cumulativeProbability(870);
      double double3 = hypergeometricDistribution0.probability(0);
      HypergeometricDistribution hypergeometricDistribution1 = null;
      hypergeometricDistribution1 = new HypergeometricDistribution((-1246), (-1246), (-1246));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3035()  throws Throwable  {
    try {
      int int0 = 33;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1015, 1015, 33);
      int[] intArray0 = hypergeometricDistribution0.sample(1015);
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      int[] intArray1 = hypergeometricDistribution0.sample(870);
      double double0 = hypergeometricDistribution0.cumulativeProbability(870);
      double double1 = hypergeometricDistribution0.upperCumulativeProbability(870);
      double double2 = hypergeometricDistribution0.probability(1015);
      hypergeometricDistribution0.reseedRandomGenerator(1015);
      hypergeometricDistribution0.reseedRandomGenerator(1015);
      Well44497b well44497b0 = new Well44497b(intArray0);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well44497b0, 1015, 67, 269);
      int int2 = hypergeometricDistribution1.sample();
      int int3 = hypergeometricDistribution1.getSupportUpperBound();
      double double3 = hypergeometricDistribution0.cumulativeProbability(1015);
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      double double4 = hypergeometricDistribution1.probability(67);
      int int5 = hypergeometricDistribution0.getSupportLowerBound();
      double double5 = hypergeometricDistribution1.probability(1315);
      // Declared exception: org.apache.commons.math3.exception.OutOfRangeException
      // -1 out of [0, 1] range
      hypergeometricDistribution0.inverseCumulativeProbability((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1916()  throws Throwable  {
    try {
      int int0 = 1015;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1015, 1015, 862);
      double double0 = hypergeometricDistribution0.upperCumulativeProbability((-1008));
      int[] intArray0 = hypergeometricDistribution0.sample(1015);
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.probability(862);
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      double double2 = hypergeometricDistribution0.cumulativeProbability(1364);
      double double3 = hypergeometricDistribution0.probability(862);
      int int3 = 1372;
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(1364, 862, 1015);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution1.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1093()  throws Throwable  {
    try {
      JDKRandomGenerator jDKRandomGenerator0 = new JDKRandomGenerator();
      LongStream longStream0 = jDKRandomGenerator0.longs(1664525L, 0L, 4499201580859392L);
      double double0 = jDKRandomGenerator0.nextDouble();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(jDKRandomGenerator0, 245, 245, 1);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1121));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int0 = hypergeometricDistribution0.sample();
      double double3 = hypergeometricDistribution0.calculateNumericalVariance();
      double double4 = hypergeometricDistribution0.probability(1);
      LongStream longStream1 = jDKRandomGenerator0.longs();
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(jDKRandomGenerator0, 835, 1, 245);
      int int1 = hypergeometricDistribution1.getPopulationSize();
      int int2 = hypergeometricDistribution0.getSupportUpperBound();
      double double5 = hypergeometricDistribution0.cumulativeProbability(621);
      int int3 = hypergeometricDistribution1.getSupportLowerBound();
      int int4 = hypergeometricDistribution0.getSampleSize();
      HypergeometricDistribution hypergeometricDistribution2 = null;
      hypergeometricDistribution2 = new HypergeometricDistribution((-1121), 0, (-1121));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test712()  throws Throwable  {
    try {
      JDKRandomGenerator jDKRandomGenerator0 = new JDKRandomGenerator();
      int int0 = 245;
      LongStream longStream0 = jDKRandomGenerator0.longs(1664525L, 0L, 4499201580859392L);
      double double0 = jDKRandomGenerator0.nextDouble();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(jDKRandomGenerator0, 245, 245, 1);
      double double1 = hypergeometricDistribution0.cumulativeProbability((-1121));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      int int1 = hypergeometricDistribution0.sample();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      double double3 = hypergeometricDistribution0.calculateNumericalVariance();
      double double4 = hypergeometricDistribution0.probability(1);
      LongStream longStream1 = jDKRandomGenerator0.longs();
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(jDKRandomGenerator0, 835, 1, 245);
      int int3 = hypergeometricDistribution1.getPopulationSize();
      int int4 = hypergeometricDistribution0.getSupportUpperBound();
      double double5 = hypergeometricDistribution0.cumulativeProbability(621);
      int int5 = hypergeometricDistribution1.getSupportLowerBound();
      int int6 = hypergeometricDistribution0.getSampleSize();
      HypergeometricDistribution hypergeometricDistribution2 = null;
      hypergeometricDistribution2 = new HypergeometricDistribution(jDKRandomGenerator0, (-832), 835, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2425()  throws Throwable  {
    try {
      Well44497b well44497b0 = new Well44497b(0L);
      double double0 = well44497b0.nextGaussian();
      int int0 = well44497b0.nextInt();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well44497b0, 2, 2, 2);
      long long0 = well44497b0.nextLong();
      int int1 = hypergeometricDistribution0.sample();
      double double1 = hypergeometricDistribution0.cumulativeProbability(2);
      float float0 = well44497b0.nextFloat();
      double double2 = hypergeometricDistribution0.probability((-3478));
      well44497b0.setSeed(0L);
      int int2 = well44497b0.nextInt();
      double double3 = hypergeometricDistribution0.cumulativeProbability((-1024397512), 1216);
      double double4 = hypergeometricDistribution0.upperCumulativeProbability(0);
      double double5 = hypergeometricDistribution0.upperCumulativeProbability(0);
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double6 = hypergeometricDistribution0.getNumericalVariance();
      int int4 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int5 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double7 = hypergeometricDistribution0.cumulativeProbability(2);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(967599947);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38_dup1()  throws Throwable  {
    try {
      JDKRandomGenerator jDKRandomGenerator0 = new JDKRandomGenerator();
      int int0 = 245;
      LongStream longStream0 = jDKRandomGenerator0.longs(1664525L, 0L, 4499201580859392L);
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(jDKRandomGenerator0, 245, 245, 1);
      double double0 = hypergeometricDistribution0.cumulativeProbability((-1121));
      int int1 = hypergeometricDistribution0.getSupportUpperBound();
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      int int2 = hypergeometricDistribution0.sample();
      int int3 = hypergeometricDistribution0.getSupportLowerBound();
      double double2 = hypergeometricDistribution0.calculateNumericalVariance();
      double double3 = hypergeometricDistribution0.probability(1);
      LongStream longStream1 = jDKRandomGenerator0.longs();
      int int4 = hypergeometricDistribution0.getPopulationSize();
      // Undeclared exception: java.lang.IllegalArgumentException
      // size must be non-negative
      jDKRandomGenerator0.ints((long) (-1121));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2343()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a();
      int int0 = 775;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(775, 358, 358);
      int int1 = hypergeometricDistribution0.sample();
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(358);
      double double1 = hypergeometricDistribution0.probability((-1106));
      int int3 = (-392);
      int int4 = (-542);
      int int5 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.6581691380125367E-231, (-392), (-542));
      int int6 = (-1);
      double double2 = hypergeometricDistribution0.cumulativeProbability((-1), 166);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1632()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a();
      int int0 = 775;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(775, 358, 358);
      int int1 = hypergeometricDistribution0.sample();
      int int2 = hypergeometricDistribution0.getNumberOfSuccesses();
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(358);
      double double1 = hypergeometricDistribution0.probability((-1106));
      int int3 = (-542);
      int int4 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.6581691380125367E-231, (-392), (-542));
      int int5 = (-1);
      double double2 = hypergeometricDistribution0.cumulativeProbability((-1), 166);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5057()  throws Throwable  {
    try {
      int[] intArray0 = new int[0];
      Well1024a well1024a0 = new Well1024a(intArray0);
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)21;
      byteArray0[1] = (byte) (-99);
      byteArray0[2] = (byte)122;
      byteArray0[3] = (byte) (-1);
      byteArray0[4] = (byte)39;
      byteArray0[5] = (byte) (-1);
      well1024a0.nextBytes(byteArray0);
      int int0 = well1024a0.nextInt();
      int int1 = well1024a0.nextInt();
      long long0 = well1024a0.nextLong();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well1024a0, 1860, 0, 374);
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(1860);
      double double1 = hypergeometricDistribution0.cumulativeProbability((int) (byte)80);
      int int2 = well1024a0.nextInt();
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2214);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5003()  throws Throwable  {
    try {
      int[] intArray0 = new int[0];
      Well1024a well1024a0 = new Well1024a(intArray0);
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)21;
      byteArray0[1] = (byte) (-99);
      byteArray0[2] = (byte)122;
      byteArray0[3] = (byte)122;
      byteArray0[4] = (byte)39;
      byteArray0[5] = (byte) (-1);
      well1024a0.nextBytes(byteArray0);
      int int0 = well1024a0.nextInt();
      int int1 = well1024a0.nextInt();
      double double0 = well1024a0.nextGaussian();
      long long0 = well1024a0.nextLong();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well1024a0, 1861, 0, 374);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(1861);
      double double2 = hypergeometricDistribution0.probability(1420);
      double double3 = hypergeometricDistribution0.cumulativeProbability((int) (byte)80);
      int int2 = well1024a0.nextInt();
      double double4 = hypergeometricDistribution0.getNumericalVariance();
      int int3 = hypergeometricDistribution0.getPopulationSize();
      double double5 = hypergeometricDistribution0.cumulativeProbability(1133);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2214);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4882()  throws Throwable  {
    try {
      int[] intArray0 = new int[0];
      Well1024a well1024a0 = new Well1024a(intArray0);
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)21;
      byteArray0[1] = (byte) (-99);
      byteArray0[2] = (byte)122;
      byteArray0[3] = (byte) (-1);
      byteArray0[4] = (byte)39;
      byteArray0[5] = (byte) (-1);
      well1024a0.nextBytes(byteArray0);
      int int0 = well1024a0.nextInt();
      int int1 = well1024a0.nextInt();
      double double0 = well1024a0.nextGaussian();
      long long0 = well1024a0.nextLong();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well1024a0, 1860, 0, 374);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(1860);
      double double2 = hypergeometricDistribution0.cumulativeProbability((int) (byte)80);
      int int2 = well1024a0.nextInt();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2214);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4827()  throws Throwable  {
    try {
      int[] intArray0 = new int[0];
      Well1024a well1024a0 = new Well1024a(intArray0);
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)21;
      byteArray0[1] = (byte) (-99);
      byteArray0[2] = (byte)122;
      byteArray0[3] = (byte) (-1);
      byteArray0[4] = (byte)39;
      byteArray0[5] = (byte) (-1);
      well1024a0.nextBytes(byteArray0);
      int int0 = well1024a0.nextInt();
      int int1 = well1024a0.nextInt();
      double double0 = well1024a0.nextGaussian();
      long long0 = well1024a0.nextLong();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well1024a0, 1861, 0, 374);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(1861);
      double double2 = hypergeometricDistribution0.cumulativeProbability((int) (byte)80);
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2214);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3460()  throws Throwable  {
    try {
      int[] intArray0 = new int[0];
      Well1024a well1024a0 = new Well1024a(intArray0);
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)21;
      byteArray0[1] = (byte) (-99);
      byteArray0[2] = (byte)122;
      byteArray0[3] = (byte) (-1);
      byteArray0[4] = (byte)39;
      byteArray0[5] = (byte) (-1);
      well1024a0.nextBytes(byteArray0);
      int int0 = well1024a0.nextInt();
      int int1 = well1024a0.nextInt();
      double double0 = well1024a0.nextGaussian();
      long long0 = well1024a0.nextLong();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well1024a0, 1861, 0, 374);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(1861);
      double double2 = hypergeometricDistribution0.cumulativeProbability((int) (byte)80);
      int int2 = well1024a0.nextInt();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2214);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4849()  throws Throwable  {
    try {
      Well512a well512a0 = new Well512a();
      int int0 = 358;
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(775, 358, 358);
      int int1 = hypergeometricDistribution0.getNumberOfSuccesses();
      int int2 = hypergeometricDistribution0.getSupportLowerBound();
      Well512a well512a1 = new Well512a();
      well512a1.setSeed((-1756L));
      int int3 = 157;
      double double0 = hypergeometricDistribution0.cumulativeProbability(157);
      double double1 = hypergeometricDistribution0.upperCumulativeProbability((-1));
      double double2 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.inverseCumulativeProbability(1.4842534265191358E-8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1824()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(151, 2, 1);
      int int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(2, 1, (-1788));
      double double0 = hypergeometricDistribution0.upperCumulativeProbability(2);
      double double1 = hypergeometricDistribution0.probability(2);
      double double2 = hypergeometricDistribution0.cumulativeProbability(151);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(3190);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3300()  throws Throwable  {
    try {
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(1705, 1705, 1705);
      int int0 = hypergeometricDistribution0.sample();
      double double0 = hypergeometricDistribution0.getNumericalVariance();
      double double1 = hypergeometricDistribution0.calculateNumericalVariance();
      int int1 = hypergeometricDistribution0.getSupportLowerBound();
      int int2 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      int int3 = hypergeometricDistribution0.inverseCumulativeProbability(0.0);
      hypergeometricDistribution0.reseedRandomGenerator(2819561105158720014L);
      double double2 = hypergeometricDistribution0.cumulativeProbability(1705);
      hypergeometricDistribution0.reseedRandomGenerator((-16L));
      int int4 = 1355;
      Well512a well512a0 = new Well512a();
      long long0 = well512a0.nextLong();
      int int5 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.0, 1705, 3418);
      hypergeometricDistribution0.reseedRandomGenerator(3418);
      int int6 = hypergeometricDistribution0.sample();
      double double3 = hypergeometricDistribution0.upperCumulativeProbability(2957);
      int[] intArray0 = hypergeometricDistribution0.sample(1705);
      Well19937a well19937a0 = new Well19937a(intArray0);
      int int7 = hypergeometricDistribution0.sample();
      well512a0.setSeed(intArray0);
      HypergeometricDistribution hypergeometricDistribution1 = new HypergeometricDistribution(well512a0, 1705, 1355, 1018);
      double double4 = hypergeometricDistribution1.probability(2957);
      double double5 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution1.sample(879);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4688()  throws Throwable  {
    try {
      int[] intArray0 = new int[0];
      Well1024a well1024a0 = new Well1024a(intArray0);
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)21;
      byteArray0[1] = (byte) (-99);
      byteArray0[2] = (byte)122;
      boolean boolean0 = well1024a0.nextBoolean();
      byteArray0[3] = (byte) (-1);
      byteArray0[4] = (byte)39;
      byteArray0[5] = (byte) (-1);
      well1024a0.nextBytes(byteArray0);
      int int0 = well1024a0.nextInt();
      int int1 = well1024a0.nextInt();
      double double0 = well1024a0.nextGaussian();
      long long0 = well1024a0.nextLong();
      HypergeometricDistribution hypergeometricDistribution0 = new HypergeometricDistribution(well1024a0, 1861, 0, 374);
      double double1 = hypergeometricDistribution0.getNumericalVariance();
      hypergeometricDistribution0.reseedRandomGenerator(1861);
      double double2 = hypergeometricDistribution0.cumulativeProbability((int) (byte)120);
      int int2 = well1024a0.nextInt();
      double double3 = hypergeometricDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      hypergeometricDistribution0.sample(2214);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}