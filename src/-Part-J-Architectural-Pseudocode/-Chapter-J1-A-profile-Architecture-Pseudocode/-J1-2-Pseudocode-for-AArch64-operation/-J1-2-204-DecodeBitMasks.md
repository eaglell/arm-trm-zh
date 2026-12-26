##### ​J1.2.204 DecodeBitMasks

##### J1.2.204 DecodeBitMasks

<div>

    // DecodeBitMasks()
    // ================
    // Decode AArch64 bitfield and logical immediate masks which use a similar encoding structure
    readonly func DecodeBitMasks{M}(immN : bit, imms : bits(6), immr : bits(6),
                           immediate : boolean) => (boolean, bits(M), bits(M))
    begin
        var levels : bits(6);
        var undef : boolean = FALSE;
        // Compute log2 of element size
        // 2^len must be in range [2, M]
        if immN::NOT(imms) == ‘000000x’ then
            undef = TRUE;
            return (undef, ARBITRARY : bits(M), ARBITRARY : bits(M));
        end;
        let len : integer{} = HighestSetBitNZ(immN::NOT(imms));
        assert 2 <= (2^len) && (2^len) <= M;
        // Determine s, r and s - r parameters
        levels = ZeroExtend{6}(Ones{len});
        // For logical immediates an all-ones value of s is reserved
        // since it would generate a useless all-ones result (many times)
        if immediate && (imms AND levels) == levels then
            undef = TRUE;
            return (undef, ARBITRARY : bits(M), ARBITRARY : bits(M));
        end;
        let s : integer{} = UInt(imms AND levels);
        let r : integer{} = UInt(immr AND levels);
        let diff : integer{} = s - r;    // 6-bit subtract with borrow
        let esize : integer{} = 1 << len;
        let d : integer{}     = UInt(diff[len-1:0]);
        let welem : bits(esize) = ZeroExtend{esize}(Ones{s + 1});
        let telem : bits(esize) = ZeroExtend{esize}(Ones{d + 1});
        let wmask : bits(M) = Replicate{M}(ROR(welem, r));
        let tmask : bits(M) = Replicate{M}(telem);
        return (undef, wmask, tmask);
    end;

</div>
