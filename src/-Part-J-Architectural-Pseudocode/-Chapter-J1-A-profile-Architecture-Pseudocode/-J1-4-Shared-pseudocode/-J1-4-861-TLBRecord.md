##### ​J1.4.861 TLBRecord

##### J1.4.861 TLBRecord

<div>

    // TLBRecord
    // =========
    // Translation output as a TLB payload
    type TLBRecord of record {
        context : TLBContext,
        walkstate : TTWState,
        blocksize : AddressSize,  // Number of bits directly mapped from IA to OA
        contigsize : integer,     // Number of entries log 2 marking a contiguous output range
        s1descriptor : bits(128), // Stage 1 leaf descriptor in memory (valid if the TLB caches stage 1)
        s2descriptor : bits(128)  // Stage 2 leaf descriptor in memory (valid if the TLB caches stage 2)
    };

</div>
