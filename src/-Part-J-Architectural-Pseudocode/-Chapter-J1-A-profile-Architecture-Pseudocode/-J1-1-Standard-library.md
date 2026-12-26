#### ​J1.1
Standard library

#### J1.1 Standard library

The pseudocode in this Manual is written in the Architecture Specification Language (ASL). The ASL makes use of a standard library.

Implementations of the standard library functions can be found within the [herdtools7 github repository](https://github.com/herd/herdtools7/blob/master/asllib/libdir/stdlib.asl).

The standard library implements the following functions:

- <span id="asl_standard_library_abs">`Abs(x: integer) => integer`</span>
- `Abs(x: real) => real`
- <span id="asl_standard_library_aligndown">`AlignDown{N}(x: bits(N), y: integer{1..N}) => bits(N)`</span>
- <span id="asl_standard_library_aligndownp">`AlignDownP2(x: integer, p2: integer) => integer`</span>
- `AlignDownP2{N}(x: bits(N), p2: integer{0..N}) => bits(N)`
- <span id="asl_standard_library_aligndownsize">`AlignDownSize(x: integer, size: integer) => integer`</span>
- `AlignDownSize{N}(x: bits(N), size: integer{1..2^N}) => bits(N)`
- <span id="asl_standard_library_alignup">`AlignUp{N}(x: bits(N), y: integer{1..N}) => bits(N)`</span>
- <span id="asl_standard_library_alignupp">`AlignUpP2(x: integer, p2: integer) => integer`</span>
- `AlignUpP2{N}(x: bits(N), p2: integer{0..N}) => bits(N)`
- <span id="asl_standard_library_alignupsize">`AlignUpSize(x: integer, size: integer) => integer`</span>
- `AlignUpSize{N}(x: bits(N), size: integer{1..2^N}) => bits(N)`
- <span id="asl_standard_library_asr_c">`ASR_C{N}(x: bits(N), shift: integer) => (bits(N), bit)`</span>
- <span id="asl_standard_library_asr">`ASR{N}(x: bits(N), shift: integer) => bits(N)`</span>
- <span id="asl_standard_library_bitcount">`BitCount{N}(x: bits(N)) => integer{0..N}`</span>
- <span id="asl_standard_library_ceillog">`CeilLog2(a: integer) => integer`</span>
- <span id="asl_standard_library_ceilpow">`CeilPow2(x : integer) => integer`</span>
- <span id="asl_standard_library_countleadingsignbits">`CountLeadingSignBits{N}(x: bits(N)) => integer{0..N-1}`</span>
- <span id="asl_standard_library_countleadingzerobits">`CountLeadingZeroBits{N}(x: bits(N)) => integer{0..N}`</span>
- <span id="asl_standard_library_extend">`Extend{N,M}(x: bits(M), unsigned: boolean) => bits(N)`</span>
- <span id="asl_standard_library_floorlog">`FloorLog2(a: integer) => integer`</span>
- <span id="asl_standard_library_floorpow">`FloorPow2(x : integer) => integer`</span>
- <span id="asl_standard_library_highestsetbit">`HighestSetBit{N}(x: bits(N)) => integer{-1..N-1}`</span>
- <span id="asl_standard_library_highestsetbitnz">`HighestSetBitNZ{N}(x: bits(N)) => integer{0..N-1}`</span>
- <span id="asl_standard_library_ilog">`ILog2(value : real) => integer`</span>
- <span id="asl_standard_library_isalignedp">`IsAlignedP2(x: integer, p2: integer) => boolean`</span>
- `IsAlignedP2{N}(x: bits(N), p2: integer{0..N}) => boolean`
- <span id="asl_standard_library_isalignedsize">`IsAlignedSize(x: integer, size: integer) => boolean`</span>
- `IsAlignedSize{N}(x: bits(N), size: integer{1..2^N}) => boolean`
- <span id="asl_standard_library_iseven">`IsEven(a: integer) => boolean`</span>
- <span id="asl_standard_library_isodd">`IsOdd(a: integer) => boolean`</span>
- <span id="asl_standard_library_isones">`IsOnes{N}(x: bits(N)) => boolean`</span>
- <span id="asl_standard_library_ispow">`IsPow2(x : integer) => boolean`</span>
- <span id="asl_standard_library_iszero">`IsZero{N}(x: bits(N)) => boolean`</span>
- <span id="asl_standard_library_len">`Len{N}(x: bits(N)) => integer{N}`</span>
- <span id="asl_standard_library_lowestsetbit">`LowestSetBit{N}(x: bits(N)) => integer{0..N}`</span>
- <span id="asl_standard_library_lowestsetbitnz">`LowestSetBitNZ{N}(x: bits(N)) => integer{0..N-1}`</span>
- <span id="asl_standard_library_lsl_c">`LSL_C{N}(x: bits(N), shift: integer) => (bits(N), bit)`</span>
- <span id="asl_standard_library_lsl">`LSL{N}(x: bits(N), shift: integer) => bits(N)`</span>
- <span id="asl_standard_library_lsr_c">`LSR_C{N}(x: bits(N), shift: integer) => (bits(N), bit)`</span>
- <span id="asl_standard_library_lsr">`LSR{N}(x: bits(N), shift: integer) => bits(N)`</span>
- <span id="asl_standard_library_max">`Max(a: integer, b: integer) => integer`</span>
- `Max(a: real, b: real) => real`
- <span id="asl_standard_library_min">`Min(a: integer, b: integer) => integer`</span>
- `Min(a: real, b: real) => real`
- <span id="asl_standard_library_ones">`Ones{N}() => bits(N)`</span>
- <span id="asl_standard_library_real">`Real(x: integer) => real`</span>
- <span id="asl_standard_library_replicate">`Replicate{N,M}(x: bits(M)) => bits(N)`</span>
- <span id="asl_standard_library_replicatebit">`ReplicateBit{N}(isZero: boolean) => bits(N)`</span>
- <span id="asl_standard_library_rol_c">`ROL_C{N}(x: bits(N), shift: integer) => (bits(N), bit)`</span>
- <span id="asl_standard_library_rol">`ROL{N}(x: bits(N), shift: integer) => bits(N)`</span>
- <span id="asl_standard_library_ror_c">`ROR_C{N}(x: bits(N), shift: integer) => (bits(N), bit)`</span>
- <span id="asl_standard_library_ror">`ROR{N}(x: bits(N), shift: integer) => bits(N)`</span>
- <span id="asl_standard_library_rounddown">`RoundDown(x: real) => integer`</span>
- <span id="asl_standard_library_roundtowardszero">`RoundTowardsZero(x: real) => integer`</span>
- <span id="asl_standard_library_roundup">`RoundUp(x: real) => integer`</span>
- <span id="asl_standard_library_signextend">`SignExtend{N,M}(x: bits(M)) => bits(N)`</span>
- <span id="asl_standard_library_sint">`SInt{N} (x: bits(N))`</span>
- <span id="asl_standard_library_sqrtrounded">`SqrtRounded(value : real, fracbits : integer) => real`</span>
- <span id="asl_standard_library_uint">`UInt{N} (x: bits(N)) => integer{0..2^N-1}`</span>
- <span id="asl_standard_library_zeroextend">`ZeroExtend{N,M}(x: bits(M)) => bits(N)`</span>
- <span id="asl_standard_library_zeros">`Zeros{N}() => bits(N)`</span>
