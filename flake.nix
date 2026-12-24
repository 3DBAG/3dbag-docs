{
  description = "3DBAG documentation";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";
  # Keep the catalogue revision in sync with pyproject.toml.
  inputs.specs = {
    url = "github:3DBAG/3dbag-specs/59c68e9374222d15ab9d32b0ddd342f0538a3298";
    flake = false;
  };

  outputs = { nixpkgs, specs, ... }:
    let
      forSystems = nixpkgs.lib.genAttrs [
        "aarch64-darwin"
        "x86_64-darwin"
        "aarch64-linux"
        "x86_64-linux"
      ];
    in {
      devShells = forSystems (system:
        let pkgs = nixpkgs.legacyPackages.${system};
        in {
          default = pkgs.mkShellNoCC {
            packages = with pkgs; [ git gnumake nodejs_24 python312 uv ];
            UV_PYTHON = "${pkgs.python312}/bin/python3";
          };
        });

      packages = forSystems (system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
          catalogue = pkgs.python312Packages.buildPythonPackage {
            pname = "bag3d-specs";
            version = (builtins.fromTOML (builtins.readFile "${specs}/pyproject.toml")).project.version;
            src = specs;
            pyproject = true;
            build-system = [ pkgs.python312Packages.setuptools ];
            dependencies = [ pkgs.python312Packages.jsonschema ];
          };
          python = pkgs.python312.withPackages (ps: [ catalogue ps.tabulate ]);
        in {
          default = pkgs.buildNpmPackage {
            pname = "3dbag-docs";
            version = (builtins.fromJSON (builtins.readFile ./package.json)).version;
            src = ./.;
            nodejs = pkgs.nodejs_24;
            npmDeps = pkgs.importNpmLock { npmRoot = ./.; };
            npmConfigHook = pkgs.importNpmLock.npmConfigHook;

            ASTRO_TELEMETRY_DISABLED = "1";
            preBuild = ''
              make gen PYTHON=${python}/bin/python
            '';

            installPhase = ''
              cp -r dist "$out"
            '';
          };
        });
    };
}
