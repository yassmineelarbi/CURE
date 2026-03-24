/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package com.sjprogramming.restapi.controller;


import com.sjprogramming.restapi.entity.student;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.bind.annotation.CrossOrigin;

import java.util.List;
import java.util.Optional;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import com.sjprogramming.restapi.repository.StudentRepository;
import java.util.HashMap;
import java.util.Map;

/**
 *
 * @author yassmine el arbi
 */
@RestController
@RequestMapping("/students")
@CrossOrigin(origins="*")
public class Studentcontroller {

    @Autowired
    private StudentRepository repo;
    
    

    // GET http://localhost:8080/springbootrestapiproject/students/get
    @GetMapping("/get")
    public ResponseEntity<List<student>> getAllStudents() {
        return new ResponseEntity<>(repo.findAll(), HttpStatus.OK);
    }

    // GET http://localhost:8080/springbootrestapiproject/students/id
    @GetMapping("/{id}")
    public ResponseEntity<student> getStudentById(@PathVariable("id") long id) {
        Optional<student> student = repo.findById(id);
        return new ResponseEntity<>(student.get(), HttpStatus.OK);
    }

    // POST http://localhost:8080/springbootrestapiproject/students/create
    @PostMapping("/create")
    public ResponseEntity<?> createStudent(@RequestBody student newStudent) {
        try {
            
            if (newStudent.getEmail() != null) {
            newStudent.setEmail(newStudent.getEmail()); 
            }
           
            
            // Sauvegarder l'étudiant
            student savedStudent = repo.save(newStudent);
            return new ResponseEntity<>(savedStudent, HttpStatus.CREATED);

        } catch (Exception e) {
            return new ResponseEntity<>("Error creating student: " + e.getMessage(), HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    @SuppressWarnings("null")
    @PutMapping("/update/{id}")
    public ResponseEntity<student> updateStudent(@PathVariable("id") long id, @RequestBody student newStudentData) {
        try {
            Optional<student> searchedStudent = repo.findById(id);

            if (!searchedStudent.isPresent()) {
                return new ResponseEntity<>(HttpStatus.NOT_FOUND);
            }

            student existingStudent = searchedStudent.get();

            if (newStudentData.getName() != null) {
                existingStudent.setName(newStudentData.getName());
            }

            if (newStudentData.getPercentage() != null) {
                existingStudent.setPercentage(newStudentData.getPercentage());
            }
            if (newStudentData.getBranch() != null) {
                existingStudent.setBranch(newStudentData.getBranch());
            }

            if (newStudentData.getEmail() != null) {
            existingStudent.setEmail(newStudentData.getEmail()); 
            }
            
            student updatedStudent = repo.save(existingStudent);
            return new ResponseEntity<>(updatedStudent, HttpStatus.OK);
        } catch (Exception e) {
            System.out.println("eror ===>  " + e.getMessage());
            return new ResponseEntity<>(null, HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }
    
    

    // DELETE http://localhost:8080/springbootrestapiproject/students/delete/id
    @DeleteMapping("/delete/{id}")
    public ResponseEntity<HttpStatus> deleteStudent(@PathVariable("id") long id) {
        try {
            repo.deleteById(id);
            return new ResponseEntity<>(HttpStatus.NO_CONTENT);
        } catch (Exception e) {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }
    
    @GetMapping("/check-email")
    public ResponseEntity<Boolean> checkEmailExists(@RequestParam String email) {
        boolean exists = repo.findByEmail(email).isPresent();
        return ResponseEntity.ok(exists);
    }
    
    // POST http://localhost:8080/springbootrestapiproject/students/login
    @PostMapping("/login")
    public ResponseEntity<?> loginStudent(@RequestBody Map<String, String> credentials) {
        String email = credentials.get("email");
        
        if (email == null ) {
            return ResponseEntity.badRequest().body("Email is required");
        }

        Optional<student> studentOpt = repo.findByEmail(email);
        if (studentOpt== null) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND).body("Account does not exist");
        }

        student student = studentOpt.get();
        
        // DIRECT PASSWORD COMPARISON (NOT SECURE FOR PRODUCTION)
        

        // Create response without sensitive data
        Map<String, Object> response = new HashMap<>();
        response.put("name", student.getName());
        response.put("email", student.getEmail());
        
        return ResponseEntity.ok(response);
    }
}
