import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";

export default function Portfolio() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-blue-900 to-blue-500 text-white">
      {/* Navbar */}
      <div className="flex justify-between items-center p-6">
        <h1 className="text-2xl font-bold">AZKA BIMA PRADANA</h1>
        <Button className="bg-white text-blue-900">Contact</Button>
      </div>

      {/* Hero Section */}
      <div className="flex flex-col items-center justify-center text-center px-6 mt-20">
        <motion.h2
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="text-4xl md:text-6xl font-bold mb-6"
        >
          Hi, I'm Azka 👋
        </motion.h2>

        <motion.p
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3, duration: 0.8 }}
          className="text-lg md:text-xl max-w-xl mb-8"
        >
          A student who loves technology, creativity, and building cool projects.
        </motion.p>

        <Button className="bg-white text-blue-900 px-6 py-3 text-lg rounded-2xl">
          View My Work
        </Button>
      </div>

      {/* About Section */}
      <div className="p-10 mt-20 max-w-4xl mx-auto text-center">
        <h2 className="text-3xl font-bold mb-4">About Me</h2>
        <p className="text-lg">
          Hello! My name is Azka Bima Pradana. I am passionate about learning new things, especially in technology and design. I enjoy creating projects like Arduino, websites, and digital designs.
        </p>
      </div>

      {/* Skills Section */}
      <div className="p-10 mt-10">
        <h2 className="text-3xl font-bold text-center mb-8">My Skills</h2>
        <div className="grid md:grid-cols-3 gap-6">
          {["Arduino", "Web Development", "Design Canva"].map((skill, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.2 }}
              className="bg-white text-blue-900 p-6 rounded-2xl shadow-lg text-center"
            >
              <h3 className="text-xl font-semibold">{skill}</h3>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Projects Section */}
      <div className="p-10 mt-10">
        <h2 className="text-3xl font-bold text-center mb-8">My Projects</h2>
        <div className="grid md:grid-cols-3 gap-6">
          {["ESP32 OLED Project", "Canva Templates", "School Assignments"].map((project, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.2 }}
              className="bg-white text-blue-900 p-6 rounded-2xl shadow-lg"
            >
              <h3 className="text-xl font-semibold mb-2">{project}</h3>
              <p>Short description of the project.</p>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Contact Section */}
      <div className="p-10 mt-10 text-center">
        <h2 className="text-3xl font-bold mb-4">Contact Me</h2>
        <p>Email: azka@email.com</p>
      </div>

      {/* Footer */}
      <div className="text-center p-6 mt-10 border-t border-blue-300">
        <p>© 2026 AZKA BIMA PRADANA. All rights reserved.</p>
      </div>
    </div>
  );
}
