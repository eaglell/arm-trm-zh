##### ​J1.2.231 ExtendReg

##### J1.2.231 ExtendReg

<div>

    // ExtendReg()
    // ===========
    // Perform a register extension and shift
    func ExtendReg{N}(reg : integer, exttype : ExtendType, shift : integer{0..4}) => bits(N)
    begin
        let val : bits(N) = X{N}(reg);
        var unsigned : boolean;
        var len : ESize;
        case exttype of
            when ExtendType_SXTB =>
                unsigned = FALSE;
                len = 8;
            when ExtendType_SXTH =>
                unsigned = FALSE;
                len = 16;
            when ExtendType_SXTW =>
                unsigned = FALSE;
                len = 32;
            when ExtendType_SXTX =>
                unsigned = FALSE;
                len = 64;
            when ExtendType_UXTB =>
                unsigned = TRUE;
                len = 8;
            when ExtendType_UXTH =>
                unsigned = TRUE;
                len = 16;
            when ExtendType_UXTW =>
                unsigned = TRUE;
                len = 32;
            when ExtendType_UXTX =>
                unsigned = TRUE;
                len = 64;
        end;
        // Sign or zero extend bottom LEN bits of register and shift left by SHIFT
        let nbits : integer{} = Min(len, N) as integer{8..N};
        let extval : bits(N) = Extend{N}(val[nbits-1:0], unsigned);
        return LSL(extval, shift);
    end;

</div>
