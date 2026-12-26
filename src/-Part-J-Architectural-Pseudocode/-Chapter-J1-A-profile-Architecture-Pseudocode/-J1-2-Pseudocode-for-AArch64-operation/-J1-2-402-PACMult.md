##### ​J1.2.402 PACMult

##### J1.2.402 PACMult

<div>

    // PACMult()
    // =========
    func PACMult(Sinput : bits(64)) => bits(64)
    begin
        var t0 : bits(4);
        var t1 : bits(4);
        var t2 : bits(4);
        var t3 : bits(4);
        var Soutput : bits(64);
        for i = 0 to 3 do
            t0[3:0] = ROL(Sinput[(((i+8)) * 4) +: 4], 1) XOR ROL(Sinput[(((i+4)) * 4) +: 4], 2);
            t0[3:0] = t0[3:0] XOR ROL(Sinput[(i * 4) +: 4], 1);
            t1[3:0] = ROL(Sinput[(((i+12)) * 4) +: 4], 1) XOR ROL(Sinput[(((i+4)) * 4) +: 4], 1);
            t1[3:0] = t1[3:0] XOR ROL(Sinput[(i * 4) +: 4], 2);
            t2[3:0] = ROL(Sinput[(((i+12)) * 4) +: 4], 2) XOR ROL(Sinput[(((i+8)) * 4) +: 4], 1);
            t2[3:0] = t2[3:0] XOR ROL(Sinput[(i * 4) +: 4], 1);
            t3[3:0] = ROL(Sinput[(((i+12)) * 4) +: 4], 1) XOR ROL(Sinput[(((i+8)) * 4) +: 4], 2);
            t3[3:0] = t3[3:0] XOR ROL(Sinput[(((i+4)) * 4) +: 4], 1);
            Soutput[(i * 4) +: 4] = t3[3:0];
            Soutput[(((i+4)) * 4) +: 4] = t2[3:0];
            Soutput[(((i+8)) * 4) +: 4] = t1[3:0];
            Soutput[(((i+12)) * 4) +: 4] = t0[3:0];
        end;
        return Soutput;
    end;

</div>
