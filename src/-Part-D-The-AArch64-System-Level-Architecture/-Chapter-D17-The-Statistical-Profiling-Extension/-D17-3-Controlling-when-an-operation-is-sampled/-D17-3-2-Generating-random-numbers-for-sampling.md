##### ​D17.3.2 Generating random numbers for
sampling

##### D17.3.2 Generating random numbers for sampling

The random number generator is <span class="small">IMPLEMENTATION DEFINED</span>. Implementations might use a pseudorandom number. The random number generator must be reset into a useable state. An implementation might include <span class="small">IMPLEMENTATION DEFINED</span> registers to further configure the random number generator.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the PE adds the random number to the sample interval counter prior to counting down the interval, or after the counter reaches zero and the counter has been reloaded.
