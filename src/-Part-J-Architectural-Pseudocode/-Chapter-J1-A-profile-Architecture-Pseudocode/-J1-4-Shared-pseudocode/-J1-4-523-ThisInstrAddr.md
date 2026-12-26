##### ​J1.4.523 ThisInstrAddr

##### J1.4.523 ThisInstrAddr

<div>

    // ThisInstrAddr()
    // ===============
    // Return address of the current instruction.
    func ThisInstrAddr{N}() => bits(N)
    begin
        assert N == 64 || (N == 32 && UsingAArch32());
        return _PC[N-1:0];
    end;

</div>
