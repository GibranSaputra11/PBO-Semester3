// File: Mahasiswa.js
import chalk from "chalk";
import figlet from "figlet";
import boxen from "boxen";

class Mahasiswa {
  #nama;
  #nim;

  constructor(nama, nim) {
    this.#nama = nama;
    this.#nim = nim;
  }

  tampilProfil() {
    const title = figlet.textSync("Profil Mahasiswa", { font: "Standard" });
    console.log(chalk.cyan(title));

    const info = `
${chalk.yellow("Nama")} : ${chalk.green(this.#nama)}
${chalk.yellow("NIM")}  : ${chalk.green(this.#nim)}
    `;

    console.log(
      boxen(info, {
        padding: 1,
        borderColor: "magenta",
        borderStyle: "round",
        title: "Data Mahasiswa",
        titleAlignment: "center",
      })
    );
  }
}

// ==== Contoh penggunaan ====
const mhs1 = new Mahasiswa("Andi", 12345);
mhs1.tampilProfil();