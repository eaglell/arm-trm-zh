##### ​0x83A2, N3_CACHE_HIT_RD,
Cache at distance 3, demand access hit, read

##### `0x83A2`, N3_CACHE_HIT_RD, Cache at distance 3, demand access hit, read

The counter counts each cache hit at distance 3 due to a demand read.

The cache distance indicates the relative distance that the return data has traveled. The distance is a relative distance that is defined at the system level, allowing flexibility of use for different systems that may have differing levels of hierarchy.

Cache distance 3 represents a further distance of travel than cache distance 2.

The interpretation of distance is <span class="small">IMPLEMENTATION DEFINED</span>, and should be the same for all PEs in the base system, and the same for both cache and memory distances.
