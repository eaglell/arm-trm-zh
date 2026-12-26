##### ​J1.2.463 CounterToPredicate

##### J1.2.463 CounterToPredicate

<div>

    // CounterToPredicate()
    // ====================
    func CounterToPredicate{width}(pred : bits(16)) => bits(width)
    begin
        var count : integer;
        var esize : ESize;
        var elements : integer;
        let VL : VecLen  = CurrentVL();
        let PL : PredLen = VL DIV 8;
        let maxbit : integer{} = FloorLog2(PL * 4) as integer{6..10};
        var result : bits(PL*4);
        let invert : boolean = pred[15] == ‘1’;
        assert width == PL || width == PL*2 || width == PL*3 || width == PL*4;
        case pred[3:0] of
            when ‘0000’ =>
                return Zeros{width};
            when ‘xxx1’ =>
                count = UInt(pred[maxbit:1]);
                esize = 8;
            when ‘xx10’ =>
                count = UInt(pred[maxbit:2]);
                esize = 16;
            when ‘x100’ =>
                count = UInt(pred[maxbit:3]);
                esize = 32;
            when ‘1000’ =>
                count = UInt(pred[maxbit:4]);
                esize = 64;
        end;
        elements = (VL * 4) DIV esize;
        result = Zeros{PL*4};
        let psize : integer{} = esize DIV 8;
        for e = 0 to elements-1 do
            var pbit : bit = if e < count then ‘1’ else ‘0’;
            if invert then
                pbit = NOT(pbit);
            end;
            result[(e * psize) +: psize] = ZeroExtend{psize}(pbit);
        end;
        return result[width-1:0];
    end;

</div>
