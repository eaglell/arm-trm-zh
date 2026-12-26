##### ​J1.2.318 MemAtomicInt

##### J1.2.318 MemAtomicInt

<div>

    // MemAtomicInt()
    // ==============
    // Performs Integer Atomic operation
    func MemAtomicInt{N}(modop : MemAtomicOp, op1 : bits(N), op2 : bits(N), cmpop : bits(N)
                        ) => (bits(N), boolean, bits(N))
    begin
        var result : bits(N);
        var cmpfail : boolean = FALSE;
        var retvalue : bits(N) = op1;
        case modop of
            when MemAtomicOp_ADD    => result = op1 + op2;
            when MemAtomicOp_BIC    => result = op1 AND NOT(op2);
            when MemAtomicOp_EOR    => result = op1 XOR op2;
            when MemAtomicOp_ORR    => result = op1 OR op2;
            when MemAtomicOp_SMAX   => result = Max(SInt(op1), SInt(op2))[N-1:0];
            when MemAtomicOp_SMIN   => result = Min(SInt(op1), SInt(op2))[N-1:0];
            when MemAtomicOp_UMAX   => result = Max(UInt(op1), UInt(op2))[N-1:0];
            when MemAtomicOp_UMIN   => result = Min(UInt(op1), UInt(op2))[N-1:0];
            when MemAtomicOp_SWP    => result = op2;
            when MemAtomicOp_CAS    => (result, cmpfail, retvalue) = CASCompare{N}(op1, cmpop, op2);
            when MemAtomicOp_GCSSS1 => (result, cmpfail, retvalue) = CASCompare{N}(op1, cmpop, op2);
        end;
        return (result, cmpfail, retvalue);
    end;

</div>
