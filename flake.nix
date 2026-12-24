{
  description = "Adroit logos and the terms for using them";

  inputs = {
    nixpkgs.url = "https://channels.nixos.org/nixos-unstable/nixexprs.tar.xz";
  };

  outputs =
    { nixpkgs, ... }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "aarch64-darwin"
      ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShell {
          packages = [
            # What the guide and the tests measure the SVGs with, and the design studies draw with.
            (pkgs.python3.withPackages (ps: [
              ps.fonttools
              ps.shapely
              ps.uharfbuzz
            ]))
            # What scripts/png.sh renders and compresses the PNGs with.
            pkgs.librsvg
            pkgs.oxipng
          ];
        };
      });

      formatter = forAllSystems (pkgs: pkgs.nixfmt);
    };
}
