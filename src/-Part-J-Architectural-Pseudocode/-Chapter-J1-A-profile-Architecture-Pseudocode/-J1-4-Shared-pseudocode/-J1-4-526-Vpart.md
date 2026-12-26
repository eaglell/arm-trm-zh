##### ​J1.4.526 Vpart

##### J1.4.526 Vpart

<div>

    // Vpart - accessor
    // ================
    accessor Vpart{width : ESize}(n : integer, part : integer) <=> value : bits(width)
    begin
        // Reads a 128-bit SIMD&FP register in up to two parts:
        //  part 0 returns the bottom 8, 16, 32 or 64 bits of a value held in the register;
        //  part 1 returns the top half of the bottom 64 bits or the top half of the 128-bit
        //  value held in the register.
        getter
            assert n >= 0 && n <= 31;
            assert part IN {0, 1};
            if part == 0 then
                assert width < 128;
                return V{width}(n);
            else
                assert width IN {32, 64};
                let vreg : bits(128) = V{128}(n);
                return vreg[(width * 2)-1:width];
            end;
        end;
        setter
        // Writes a 128-bit SIMD&FP register in up to two parts:
        //  part 0 zero extends a 8, 16, 32, or 64-bit value to fill the whole register;
        //  part 1 inserts a 64-bit value into the top half of the register.
            assert n >= 0 && n <= 31;
            assert part IN {0, 1};
            if part == 0 then
                assert width < 128;
                V{width}(n) = value;
            else
                assert width == 64;
                let vreg : bits(64) = V{64}(n);
                V{128}(n) = value[63:0] :: vreg;
            end;
        end;
    end;

</div>
