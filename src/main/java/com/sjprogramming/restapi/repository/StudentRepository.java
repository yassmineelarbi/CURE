/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package com.sjprogramming.restapi.repository;
import com.sjprogramming.restapi.entity.student;
import java.util.Optional;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

/**
 *
 * @author yassmine el arbi
 */

@Repository
public interface StudentRepository extends JpaRepository<student, Long> {
        Optional<student> findByEmail(String email);

}


